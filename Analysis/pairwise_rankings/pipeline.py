from __future__ import annotations
import argparse
import concurrent.futures
import csv
import hashlib
import json
import math
import os
import re
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import threading
import time
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Sequence

from prompts import build_pairwise_prompt, build_profile_prompt


EXPERIMENT_ROOT = Path(__file__).resolve().parent
REPO_ROOT = EXPERIMENT_ROOT.parents[1]
SETTING = "T2_measurement_free_multi_mutant_ranking"
SOURCE_ROOT = REPO_ROOT / "PFArena" / SETTING
SOURCE_ASSAY_CSV = SOURCE_ROOT / "assay.csv"
FILTERED_ROOT = EXPERIMENT_ROOT / "filtered_ground_truth" / SETTING
ARTIFACTS_ROOT = EXPERIMENT_ROOT / "artifacts"
RESULTS_ROOT = EXPERIMENT_ROOT / "results"
DB_PATH = ARTIFACTS_ROOT / "state" / "pipeline.sqlite3"
SELECTION_PATH = ARTIFACTS_ROOT / "selected_assays.json"
DEEPINFRA_BASE_URL = "https://api.deepinfra.com/v1/openai"
DEFAULT_DEEPINFRA_MODEL = "openai/gpt-oss-120b"
DEFAULT_EXCLUDED_ASSAYS = frozenset(
    {
        "FLAB_thermostability_hutchinson2023enhancement_multitm1_igg",
        "FLAB_thermostability_rosace2023automated_tm1_adalimumab",
    }
)
REQUIRED_METADATA = (
    "assay_id",
    "DMS_filename",
    "uniprot_id",
    "primary_task_class",
    "fitness_type",
    "readout_subclass",
    "wildtype_sequence",
)
PROFILE_COLUMNS = (
    "assay_id",
    "source_filename",
    "candidate",
    "prompt",
    "raw_response",
    "profile",
    "stability_score",
    "model",
    "usage_json",
    "attempt_count",
    "attempts_json",
    "errors_json",
    "status",
    "updated_at",
)


class PipelineError(RuntimeError):
    """A validation or execution error in the experiment."""


@dataclass(frozen=True)
class Completion:
    text: str
    usage: Mapping[str, Any]


def utc_timestamp() -> str:
    import datetime

    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def sha256_text(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def model_slug(model: str) -> str:
    """Return a safe, deterministic single-directory model label."""
    slug = re.sub(r"[^A-Za-z0-9._-]+", "--", model.strip()).strip(".-")
    if not slug:
        raise PipelineError("model identifier does not contain any filesystem-safe characters")
    return slug


def state_model_id(provider: str, model: str) -> str:
    """Disambiguate durable cache entries across API providers."""
    return f"{provider}::{model}"


def atomic_write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary = tempfile.mkstemp(prefix=f".{path.name}.", dir=path.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as handle:
            handle.write(text)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temporary, path)
    except BaseException:
        try:
            os.unlink(temporary)
        except FileNotFoundError:
            pass
        raise


def atomic_write_json(path: Path, value: Any) -> None:
    atomic_write_text(path, json.dumps(value, indent=2, sort_keys=True) + "\n")


def atomic_write_csv(path: Path, fieldnames: Sequence[str], rows: Iterable[Mapping[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary = tempfile.mkstemp(prefix=f".{path.name}.", dir=path.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=fieldnames, extrasaction="ignore", lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temporary, path)
    except BaseException:
        try:
            os.unlink(temporary)
        except FileNotFoundError:
            pass
        raise


def read_csv(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames:
            raise PipelineError(f"CSV has no header: {path}")
        return list(reader.fieldnames), list(reader)


def read_assay_rows(path: Path = SOURCE_ASSAY_CSV) -> list[dict[str, str]]:
    fieldnames, rows = read_csv(path)
    missing = set(REQUIRED_METADATA) - set(fieldnames)
    if missing:
        raise PipelineError(f"{path} missing metadata columns: {sorted(missing)}")
    return rows


def is_stability_assay(row: Mapping[str, str]) -> bool:
    """Return true only for unambiguous stability metadata.

    Broad abundance/expression proxies are deliberately excluded even if their
    primary class is labelled stability.
    """
    assay_id = (row.get("assay_id") or "").lower()
    primary = (row.get("primary_task_class") or "").lower()
    fitness = (row.get("fitness_type") or "").lower()
    readout = (row.get("readout_subclass") or "").lower()
    subtype = (row.get("fitness_subtype") or "").lower()
    decision_text = " ".join((assay_id, primary, fitness, readout, subtype))
    excluded = (
        "binding",
        "activity",
        "expression",
        "abundance",
        "fluorescence",
        "editing",
        "fitness_proxy",
    )
    if any(term in decision_text for term in excluded):
        return False
    direct = ("thermostability", "protein_stability", "folding_stability", "thermal_stability")
    return primary == "stability" and fitness == "stability" and any(term in decision_text for term in direct)


def normalize_assay_list(values: Sequence[str] | None) -> list[str] | None:
    if not values:
        return None
    result: list[str] = []
    for value in values:
        result.extend(part.strip() for part in value.split(",") if part.strip())
    return result


def select_assays(
    rows: Sequence[Mapping[str, str]],
    requested: Sequence[str] | None = None,
    max_assays: int = 5,
) -> list[dict[str, str]]:
    eligible = {row["assay_id"]: dict(row) for row in rows if is_stability_assay(row)}
    if requested:
        missing = [assay for assay in requested if assay not in eligible]
        if missing:
            raise PipelineError(f"requested assays are absent or not unambiguous stability assays: {missing}")
        chosen = [eligible[assay] for assay in requested]
    else:
        chosen = [
            eligible[key]
            for key in sorted(eligible)
            if key not in DEFAULT_EXCLUDED_ASSAYS
        ]
    if max_assays < 1:
        raise PipelineError("--max-assays must be positive")
    chosen = chosen[:max_assays]
    if not chosen:
        raise PipelineError("no eligible stability assays selected")
    return chosen


def candidate_path(row: Mapping[str, str], root: Path = SOURCE_ROOT) -> Path:
    relative = Path(row["DMS_filename"])
    if relative.is_absolute() or ".." in relative.parts:
        raise PipelineError(f"unsafe DMS_filename: {relative}")
    path = root / relative
    if not path.is_file():
        raise PipelineError(f"candidate CSV does not exist: {path}")
    return path


def read_candidates(path: Path, max_candidates: int | None = None) -> list[str]:
    """Load only candidate identifiers, never measurements or mutated sequences."""
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames or "mutant" not in reader.fieldnames:
            raise PipelineError(f"{path} missing mutant column")
        candidates: list[str] = []
        for row in reader:
            mutant = (row.get("mutant") or "").strip()
            if not mutant:
                raise PipelineError(f"{path} contains an empty mutant")
            candidates.append(mutant)
            if max_candidates is not None and len(candidates) >= max_candidates:
                break
    if not candidates:
        raise PipelineError(f"{path} contains no candidates")
    duplicates = [name for name, count in Counter(candidates).items() if count > 1]
    if duplicates:
        raise PipelineError(f"{path} contains duplicate candidates: {duplicates[:5]}")
    return candidates


def copy_candidate_subset(source: Path, destination: Path, max_candidates: int | None) -> int:
    if max_candidates is None:
        candidates = read_candidates(source)
        destination.parent.mkdir(parents=True, exist_ok=True)
        fd, temporary = tempfile.mkstemp(prefix=f".{destination.name}.", dir=destination.parent)
        os.close(fd)
        try:
            shutil.copyfile(source, temporary)
            os.replace(temporary, destination)
        except BaseException:
            try:
                os.unlink(temporary)
            except FileNotFoundError:
                pass
            raise
        return len(candidates)
    fieldnames, rows = read_csv(source)
    if max_candidates < 1:
        raise PipelineError("--max-candidates must be positive")
    subset = rows[:max_candidates]
    # This is a byte-for-value benchmark copy. Downstream prompt code only reads mutant.
    atomic_write_csv(destination, fieldnames, subset)
    return len(read_candidates(destination))


def selection_document(selected: Sequence[Mapping[str, str]], counts: Mapping[str, int]) -> dict[str, Any]:
    metadata_keys = (
        "assay_id",
        "source_dataset",
        "uniprot_id",
        "DMS_filename",
        "primary_task_class",
        "fitness_type",
        "readout_subclass",
        "assay_modality",
        "fitness_subtype",
        "sequence_length",
    )
    return {
        "setting": SETTING,
        "selection_rule": (
            "eligible stability assays sorted by assay_id after excluding the two "
            "user-removed FLAb thermostability assays"
        ),
        "selected_at": utc_timestamp(),
        "assays": [
            {**{key: row.get(key, "") for key in metadata_keys}, "candidate_count": counts[row["assay_id"]]}
            for row in selected
        ],
    }


def prepare(args: argparse.Namespace) -> list[dict[str, str]]:
    source_fields, source_rows = read_csv(SOURCE_ASSAY_CSV)
    selected = select_assays(source_rows, normalize_assay_list(args.assays), args.max_assays)
    sample_candidates = read_candidates(candidate_path(selected[0]), args.max_candidates)
    profile_sample = build_profile_prompt(selected[0], sample_candidates[0])
    pair_sample = build_pairwise_prompt(selected[0], sample_candidates[0], "Profile A.", sample_candidates[min(1, len(sample_candidates) - 1)], "Profile B.")
    if "DMS_score" in profile_sample or "DMS_score" in pair_sample:
        raise PipelineError("ground-truth token leaked into a prompt")
    print(f"selected {len(selected)} assay(s):")
    for row in selected:
        print(f"  {row['assay_id']} -> {Path(row['DMS_filename']).name}")
    print("sample profile prompt:\n" + profile_sample)
    print("sample pairwise prompt:\n" + pair_sample)
    if args.dry_run:
        print("dry run: schemas and paths validated; no API calls or files written")
        return selected

    FILTERED_ROOT.mkdir(parents=True, exist_ok=True)
    counts: dict[str, int] = {}
    expected_filenames = {Path(row["DMS_filename"]).name for row in selected}
    norm_data_dir = FILTERED_ROOT / "norm_data"
    if norm_data_dir.is_dir():
        for existing in norm_data_dir.glob("*.csv"):
            if existing.name not in expected_filenames:
                existing.unlink()
    for row in selected:
        source = candidate_path(row)
        destination = FILTERED_ROOT / "norm_data" / source.name
        counts[row["assay_id"]] = copy_candidate_subset(source, destination, args.max_candidates)
    atomic_write_csv(FILTERED_ROOT / "assay.csv", source_fields, selected)
    atomic_write_json(SELECTION_PATH, selection_document(selected, counts))
    record_git_status("prepare")
    print(f"prepared filtered benchmark at {FILTERED_ROOT}")
    return selected


def load_prepared() -> list[dict[str, str]]:
    path = FILTERED_ROOT / "assay.csv"
    if not path.is_file() or not SELECTION_PATH.is_file():
        raise PipelineError("experiment is not prepared; run the prepare stage first")
    return read_assay_rows(path)


def record_git_status(label: str) -> None:
    """Record repository state while separating the new experiment tree."""
    result = subprocess.run(
        ["git", "status", "--short", "--untracked-files=all"],
        cwd=REPO_ROOT,
        check=True,
        capture_output=True,
        text=True,
    )
    outside = "\n".join(
        line for line in result.stdout.splitlines() if "experiments/t2_stability_pairwise/" not in line
    )
    if outside:
        outside += "\n"
    atomic_write_text(ARTIFACTS_ROOT / "logs" / f"git_status_{label}.txt", outside)


def extract_json(text: str) -> dict[str, Any]:
    if not text:
        raise ValueError("empty response")
    candidates = [text.strip()]
    fenced = re.search(r"```(?:json)?\s*([\s\S]*?)\s*```", text, re.IGNORECASE)
    if fenced:
        candidates.insert(0, fenced.group(1).strip())
    start = text.find("{")
    if start >= 0:
        depth = 0
        in_string = False
        escaped = False
        for index in range(start, len(text)):
            char = text[index]
            if in_string:
                if escaped:
                    escaped = False
                elif char == "\\":
                    escaped = True
                elif char == '"':
                    in_string = False
            elif char == '"':
                in_string = True
            elif char == "{":
                depth += 1
            elif char == "}":
                depth -= 1
                if depth == 0:
                    candidates.append(text[start : index + 1])
                    break
    for value in candidates:
        try:
            parsed = json.loads(value)
            if isinstance(parsed, dict):
                return parsed
        except json.JSONDecodeError:
            continue
    raise ValueError("response does not contain a JSON object")


def sentence_count(text: str) -> int:
    stripped = text.strip()
    if not stripped:
        return 0
    return len(re.findall(r"[.!?]+(?:[\"']?)(?=\s|$)", stripped))


def validate_profile_response(raw: str) -> tuple[str, int]:
    value = extract_json(raw)
    profile = value.get("profile")
    score = value.get("stability_score")
    if not isinstance(profile, str) or sentence_count(profile) != 3:
        raise ValueError("profile must contain exactly three sentences")
    if isinstance(score, bool) or not isinstance(score, int) or not 1 <= score <= 10:
        raise ValueError("stability_score must be an integer from 1 through 10")
    return profile.strip(), score


def validate_pairwise_response(raw: str, candidate_a: str, candidate_b: str) -> tuple[str, str]:
    value = extract_json(raw)
    reasoning = value.get("reasoning")
    winner = value.get("winner")
    if not isinstance(reasoning, str) or not reasoning.strip():
        raise ValueError("reasoning must be a non-empty string")
    if winner not in (candidate_a, candidate_b):
        raise ValueError("winner must exactly equal Candidate A or Candidate B")
    return reasoning.strip(), winner


def comparison_cache_key(
    assay_id: str,
    model: str,
    candidate_a: str,
    profile_a: str,
    candidate_b: str,
    profile_b: str,
) -> str:
    items = sorted(((candidate_a, sha256_text(profile_a)), (candidate_b, sha256_text(profile_b))))
    canonical = [assay_id, model, items[0][0], items[0][1], items[1][0], items[1][1]]
    return sha256_text(json.dumps(canonical, ensure_ascii=False, separators=(",", ":")))


class StateStore:
    def __init__(self, path: Path = DB_PATH):
        path.parent.mkdir(parents=True, exist_ok=True)
        self.connection = sqlite3.connect(path, check_same_thread=False, timeout=60)
        self.connection.row_factory = sqlite3.Row
        self.lock = threading.RLock()
        with self.connection:
            self.connection.execute("PRAGMA journal_mode=WAL")
            self.connection.execute("PRAGMA synchronous=FULL")
            self.connection.executescript(
                """
                CREATE TABLE IF NOT EXISTS profiles (
                    assay_id TEXT NOT NULL, source_filename TEXT NOT NULL,
                    candidate TEXT NOT NULL, prompt TEXT NOT NULL,
                    raw_response TEXT NOT NULL, profile TEXT NOT NULL,
                    stability_score INTEGER, model TEXT NOT NULL,
                    usage_json TEXT NOT NULL, attempt_count INTEGER NOT NULL,
                    attempts_json TEXT NOT NULL,
                    errors_json TEXT NOT NULL, status TEXT NOT NULL,
                    updated_at TEXT NOT NULL,
                    PRIMARY KEY (assay_id, model, candidate)
                );
                CREATE TABLE IF NOT EXISTS comparisons (
                    cache_key TEXT PRIMARY KEY, assay_id TEXT NOT NULL,
                    candidate_a TEXT NOT NULL, profile_a TEXT NOT NULL,
                    candidate_b TEXT NOT NULL, profile_b TEXT NOT NULL,
                    prompt TEXT NOT NULL, raw_response TEXT NOT NULL,
                    reasoning TEXT NOT NULL, winner TEXT NOT NULL,
                    model TEXT NOT NULL, usage_json TEXT NOT NULL,
                    attempt_count INTEGER NOT NULL, attempts_json TEXT NOT NULL,
                    errors_json TEXT NOT NULL,
                    status TEXT NOT NULL, updated_at TEXT NOT NULL
                );
                """
            )
            # Forward-compatible migration for state databases made by an earlier
            # revision of this experiment.
            for table in ("profiles", "comparisons"):
                columns = {row[1] for row in self.connection.execute(f"PRAGMA table_info({table})")}
                if "attempts_json" not in columns:
                    self.connection.execute(
                        f"ALTER TABLE {table} ADD COLUMN attempts_json TEXT NOT NULL DEFAULT '[]'"
                    )

    def close(self) -> None:
        self.connection.close()

    def profile(self, assay_id: str, model: str, candidate: str) -> dict[str, Any] | None:
        with self.lock:
            row = self.connection.execute(
                "SELECT * FROM profiles WHERE assay_id=? AND model=? AND candidate=?",
                (assay_id, model, candidate),
            ).fetchone()
        return dict(row) if row else None

    def save_profile(self, record: Mapping[str, Any]) -> None:
        values = [record.get(column, "") for column in PROFILE_COLUMNS]
        with self.lock, self.connection:
            self.connection.execute(
                f"INSERT OR REPLACE INTO profiles ({','.join(PROFILE_COLUMNS)}) VALUES ({','.join('?' for _ in PROFILE_COLUMNS)})",
                values,
            )

    def profiles_for(self, assay_id: str, model: str) -> list[dict[str, Any]]:
        with self.lock:
            rows = self.connection.execute(
                "SELECT * FROM profiles WHERE assay_id=? AND model=? ORDER BY rowid",
                (assay_id, model),
            ).fetchall()
        return [dict(row) for row in rows]

    def comparison(self, cache_key: str) -> dict[str, Any] | None:
        with self.lock:
            row = self.connection.execute("SELECT * FROM comparisons WHERE cache_key=?", (cache_key,)).fetchone()
        return dict(row) if row else None

    def save_comparison(self, record: Mapping[str, Any]) -> None:
        columns = (
            "cache_key", "assay_id", "candidate_a", "profile_a", "candidate_b", "profile_b",
            "prompt", "raw_response", "reasoning", "winner", "model", "usage_json",
            "attempt_count", "attempts_json", "errors_json", "status", "updated_at",
        )
        values = [record.get(column, "") for column in columns]
        with self.lock, self.connection:
            self.connection.execute(
                f"INSERT OR REPLACE INTO comparisons ({','.join(columns)}) VALUES ({','.join('?' for _ in columns)})",
                values,
            )


def resolve_api_config(provider: str) -> tuple[str | None, str, float]:
    """Resolve API settings without ever persisting or printing the credential."""
    if provider == "deepinfra":
        api_key = os.getenv("DEEPINFRA_API_KEY") or os.getenv("DEEPINFRA_TOKEN", "")
        base_url = os.getenv("DEEPINFRA_BASE_URL", DEEPINFRA_BASE_URL)
        timeout = float(os.getenv("DEEPINFRA_TIMEOUT", os.getenv("API_TIMEOUT", "300")))
        if not api_key:
            raise PipelineError("set DEEPINFRA_API_KEY (or DEEPINFRA_TOKEN) before DeepInfra execution")
        return base_url, api_key, timeout

    code_root = REPO_ROOT / "code"
    if str(code_root) not in sys.path:
        sys.path.insert(0, str(code_root))
    try:
        from llm.settings import API_BASE_URL, API_KEY, API_TIMEOUT
    except ImportError:
        API_BASE_URL, API_KEY, API_TIMEOUT = "", "", 300.0
    base_url = os.getenv("API_BASE_URL", API_BASE_URL)
    api_key = os.getenv("API_KEY", API_KEY)
    timeout = float(os.getenv("API_TIMEOUT", API_TIMEOUT))
    if not api_key or api_key == "sk-xxx":
        raise PipelineError("set API_KEY or configure code/llm/settings.py before OpenAI-compatible execution")
    return (base_url if base_url and base_url != "http://xxx" else None), api_key, timeout


class OpenAIChatCaller:
    def __init__(self, model: str, provider: str = "deepinfra"):
        try:
            from openai import OpenAI
        except ImportError as exc:
            raise PipelineError("the openai package is required for --execute") from exc
        base_url, api_key, timeout = resolve_api_config(provider)
        kwargs: dict[str, Any] = {
            "api_key": api_key,
            "timeout": timeout,
            "max_retries": 0,
        }
        if base_url:
            kwargs["base_url"] = base_url
        self.client = OpenAI(**kwargs)
        self.model = model
        self.provider = provider

    def __call__(self, prompt: str) -> Completion:
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
            stream=False,
        )
        content = response.choices[0].message.content or ""
        usage: Mapping[str, Any] = {}
        if response.usage is not None:
            usage = response.usage.model_dump() if hasattr(response.usage, "model_dump") else dict(response.usage)
        return Completion(content, usage)


def retry_call(
    caller: Callable[[str], Completion],
    prompt: str,
    validator: Callable[[str], Any],
    retry_runs: int,
    backoff_base: float,
) -> tuple[str, Mapping[str, Any], Any | None, list[str], int, list[dict[str, Any]]]:
    errors: list[str] = []
    attempt_records: list[dict[str, Any]] = []
    raw = ""
    usage: Mapping[str, Any] = {}
    for attempt in range(1, retry_runs + 2):
        raw = ""
        usage = {}
        try:
            completion = caller(prompt)
            raw, usage = completion.text, completion.usage
            try:
                parsed = validator(raw)
            except Exception as exc:
                attempt_records.append(
                    {
                        "attempt": attempt,
                        "raw_response": raw,
                        "usage": dict(usage),
                        "error": f"{type(exc).__name__}: {exc}",
                    }
                )
                raise
            attempt_records.append(
                {"attempt": attempt, "raw_response": raw, "usage": dict(usage), "error": ""}
            )
            return raw, usage, parsed, errors, attempt, attempt_records
        except Exception as exc:  # retries cover transport and structured-output failures
            errors.append(f"{type(exc).__name__}: {exc}")
            if not attempt_records or attempt_records[-1].get("attempt") != attempt:
                attempt_records.append(
                    {"attempt": attempt, "raw_response": raw, "usage": dict(usage), "error": errors[-1]}
                )
            if attempt <= retry_runs and backoff_base:
                time.sleep(backoff_base * (2 ** (attempt - 1)))
    return raw, usage, None, errors, retry_runs + 1, attempt_records


def profile_one(
    store: StateStore,
    row: Mapping[str, str],
    source_filename: str,
    candidate: str,
    args: argparse.Namespace,
    caller: Callable[[str], Completion],
) -> tuple[str, bool, int]:
    cache_model = state_model_id(args.provider, args.model)
    existing = store.profile(row["assay_id"], cache_model, candidate)
    if existing and existing["status"] == "success":
        if args.resume:
            return candidate, True, 0
        raise PipelineError(f"profile already exists for {row['assay_id']} / {candidate}; pass --resume")
    prompt = build_profile_prompt(row, candidate)
    raw, usage, parsed, errors, attempts, attempt_records = retry_call(
        caller, prompt, validate_profile_response, args.retry_runs, args.backoff_base
    )
    profile, score = parsed if parsed else ("", None)
    store.save_profile(
        {
            "assay_id": row["assay_id"],
            "source_filename": source_filename,
            "candidate": candidate,
            "prompt": prompt,
            "raw_response": raw,
            "profile": profile,
            "stability_score": score,
            "model": cache_model,
            "usage_json": json.dumps(usage, sort_keys=True),
            "attempt_count": attempts,
            "attempts_json": json.dumps(attempt_records, sort_keys=True),
            "errors_json": json.dumps(errors),
            "status": "success" if parsed else "failed",
            "updated_at": utc_timestamp(),
        }
    )
    return candidate, bool(parsed), attempts


def export_profiles(
    store: StateStore,
    row: Mapping[str, str],
    cache_model: str,
    model_directory: str,
) -> Path:
    records = store.profiles_for(row["assay_id"], cache_model)
    path = ARTIFACTS_ROOT / "profiles" / model_directory / f"{row['assay_id']}.csv"
    atomic_write_csv(path, PROFILE_COLUMNS, records)
    return path


def run_profile(args: argparse.Namespace, caller: Callable[[str], Completion] | None = None) -> dict[str, int]:
    selected = load_prepared()
    if args.dry_run:
        for row in selected:
            path = FILTERED_ROOT / row["DMS_filename"]
            candidates = read_candidates(path)
            print(build_profile_prompt(row, candidates[0]))
        print("dry run: no API calls made")
        return {"expected": sum(len(read_candidates(FILTERED_ROOT / row["DMS_filename"])) for row in selected), "actual": 0}
    if not args.execute and caller is None:
        raise PipelineError("profile is a paid stage; pass --execute")
    caller = caller or OpenAIChatCaller(args.model, args.provider)
    store = StateStore()
    jobs: list[tuple[dict[str, str], str, str]] = []
    for row in selected:
        path = FILTERED_ROOT / row["DMS_filename"]
        for candidate in read_candidates(path):
            jobs.append((row, path.name, candidate))
    api_attempts = 0
    failures: list[str] = []
    try:
        with concurrent.futures.ThreadPoolExecutor(max_workers=args.num_workers) as executor:
            futures = [executor.submit(profile_one, store, row, filename, candidate, args, caller) for row, filename, candidate in jobs]
            for future in concurrent.futures.as_completed(futures):
                candidate, success, attempts = future.result()
                api_attempts += attempts
                if not success:
                    failures.append(candidate)
        for row in selected:
            export_profiles(
                store,
                row,
                state_model_id(args.provider, args.model),
                model_slug(args.model),
            )
    finally:
        store.close()
    print(f"profile calls: expected={len(jobs)} actual_attempts={api_attempts} failures={len(failures)}")
    if failures:
        raise PipelineError(f"{len(failures)} profiles failed; rerun with --resume")
    return {"expected": len(jobs), "actual": api_attempts}


def validate_permutation(expected: Sequence[str], ranking: Sequence[str]) -> None:
    if len(expected) != len(set(expected)):
        raise PipelineError("source candidates contain duplicates")
    if len(ranking) != len(set(ranking)):
        raise PipelineError("ranking contains duplicate candidates")
    expected_counter, ranking_counter = Counter(expected), Counter(ranking)
    if expected_counter != ranking_counter:
        missing = list((expected_counter - ranking_counter).elements())
        invented = list((ranking_counter - expected_counter).elements())
        raise PipelineError(f"ranking is not an exact permutation (missing={missing[:5]}, invented={invented[:5]})")


def merge_sort(items: Sequence[str], compare: Callable[[str, str], str]) -> list[str]:
    """Explicit stable merge sort; compare returns either the left or right item."""
    if len(items) <= 1:
        return list(items)
    middle = len(items) // 2
    left = merge_sort(items[:middle], compare)
    right = merge_sort(items[middle:], compare)
    merged: list[str] = []
    left_index = right_index = 0
    while left_index < len(left) and right_index < len(right):
        winner = compare(left[left_index], right[right_index])
        if winner == left[left_index]:
            merged.append(left[left_index])
            left_index += 1
        elif winner == right[right_index]:
            merged.append(right[right_index])
            right_index += 1
        else:
            raise PipelineError("comparator returned an item outside the compared pair")
    merged.extend(left[left_index:])
    merged.extend(right[right_index:])
    return merged


def max_merge_comparisons(candidate_count: int) -> int:
    if candidate_count < 2:
        return 0
    ceiling = math.ceil(math.log2(candidate_count))
    return candidate_count * ceiling - (1 << ceiling) + 1


class PairwiseJudge:
    def __init__(
        self,
        store: StateStore,
        row: Mapping[str, str],
        profiles: Mapping[str, str],
        args: argparse.Namespace,
        caller: Callable[[str], Completion],
    ):
        self.store, self.row, self.profiles, self.args, self.caller = store, row, profiles, args, caller
        self.history: list[dict[str, Any]] = []
        self.api_attempts = 0
        self.cache_hits = 0
        self.fallbacks = 0

    def compare(self, candidate_a: str, candidate_b: str) -> str:
        profile_a, profile_b = self.profiles[candidate_a], self.profiles[candidate_b]
        cache_model = state_model_id(self.args.provider, self.args.model)
        key = comparison_cache_key(self.row["assay_id"], cache_model, candidate_a, profile_a, candidate_b, profile_b)
        existing = self.store.comparison(key)
        if existing and existing["status"] == "success":
            self.cache_hits += 1
            winner = existing["winner"]
            event = {**existing, "cache_hit": True, "fallback": False}
            self.history.append(event)
            return winner
        prompt = build_pairwise_prompt(self.row, candidate_a, profile_a, candidate_b, profile_b)
        validator = lambda raw: validate_pairwise_response(raw, candidate_a, candidate_b)
        raw, usage, parsed, errors, attempts, attempt_records = retry_call(
            self.caller, prompt, validator, self.args.retry_runs, self.args.backoff_base
        )
        self.api_attempts += attempts
        reasoning, winner = parsed if parsed else ("", candidate_a)
        status = "success" if parsed else "failed"
        record = {
            "cache_key": key,
            "assay_id": self.row["assay_id"],
            "candidate_a": candidate_a,
            "profile_a": profile_a,
            "candidate_b": candidate_b,
            "profile_b": profile_b,
            "prompt": prompt,
            "raw_response": raw,
            "reasoning": reasoning,
            "winner": winner,
            "model": cache_model,
            "usage_json": json.dumps(usage, sort_keys=True),
            "attempt_count": attempts,
            "attempts_json": json.dumps(attempt_records, sort_keys=True),
            "errors_json": json.dumps(errors),
            "status": status,
            "updated_at": utc_timestamp(),
        }
        self.store.save_comparison(record)
        fallback = parsed is None
        if fallback:
            self.fallbacks += 1
        self.history.append({**record, "cache_hit": False, "fallback": fallback})
        return winner


def complete_profiles(store: StateStore, row: Mapping[str, str], candidates: Sequence[str], model: str) -> dict[str, dict[str, Any]]:
    records = {record["candidate"]: record for record in store.profiles_for(row["assay_id"], model) if record["status"] == "success"}
    missing = [candidate for candidate in candidates if candidate not in records]
    if missing:
        raise PipelineError(f"{row['assay_id']} has {len(missing)} missing profiles; rank stage refused")
    return records


def write_prediction_csv(
    row: Mapping[str, str],
    candidates: Sequence[str],
    ranking: Sequence[str],
    profile_records: Mapping[str, Mapping[str, Any]],
    model: str,
    history_path: Path,
) -> Path:
    validate_permutation(candidates, ranking)
    filename = Path(row["DMS_filename"]).name
    assay_query_id = Path(filename).stem
    model_directory = model_slug(model)
    output = RESULTS_ROOT / model_directory / SETTING / "norm_data" / filename
    response = json.dumps({"ranking": list(ranking)}, ensure_ascii=False)
    reasoning = json.dumps(
        {
            "profile_csv": str(ARTIFACTS_ROOT / "profiles" / model_directory / f"{row['assay_id']}.csv"),
            "comparison_history": str(history_path),
            "method": "stable LLM pairwise merge sort",
        },
        sort_keys=True,
    )
    rows = []
    for rank, candidate in enumerate(ranking, 1):
        record = profile_records[candidate]
        rows.append(
            {
                "assay": assay_query_id,
                "mutant": candidate,
                "rank": rank,
                "model": model,
                "response": response if rank == 1 else "",
                "reasoning": reasoning if rank == 1 else "",
                "input_path": str(SOURCE_ROOT / row["DMS_filename"]),
                "usage_json": record["usage_json"],
            }
        )
    atomic_write_csv(output, ("assay", "mutant", "rank", "model", "response", "reasoning", "input_path", "usage_json"), rows)
    return output


def run_rank(args: argparse.Namespace, caller: Callable[[str], Completion] | None = None) -> dict[str, int]:
    selected = load_prepared()
    if args.dry_run:
        expected = sum(max_merge_comparisons(len(read_candidates(FILTERED_ROOT / row["DMS_filename"]))) for row in selected)
        print(f"pairwise calls: expected_max={expected} actual_attempts=0 (dry run)")
        return {"expected_max": expected, "actual": 0}
    if not args.execute and caller is None:
        raise PipelineError("rank is a paid stage; pass --execute")
    caller = caller or OpenAIChatCaller(args.model, args.provider)
    store = StateStore()
    expected_total = actual_total = cache_total = fallback_total = 0
    try:
        for row in selected:
            candidates = read_candidates(FILTERED_ROOT / row["DMS_filename"])
            records = complete_profiles(
                store,
                row,
                candidates,
                state_model_id(args.provider, args.model),
            )
            profiles = {candidate: records[candidate]["profile"] for candidate in candidates}
            judge = PairwiseJudge(store, row, profiles, args, caller)
            ranking = merge_sort(candidates, judge.compare)
            validate_permutation(candidates, ranking)
            history_path = ARTIFACTS_ROOT / "comparisons" / model_slug(args.model) / f"{row['assay_id']}.jsonl"
            atomic_write_text(history_path, "".join(json.dumps(item, sort_keys=True) + "\n" for item in judge.history))
            output = write_prediction_csv(row, candidates, ranking, records, args.model, history_path)
            maximum = max_merge_comparisons(len(candidates))
            expected_total += maximum
            actual_total += judge.api_attempts
            cache_total += judge.cache_hits
            fallback_total += judge.fallbacks
            print(
                f"{row['assay_id']}: candidates={len(candidates)} expected_max={maximum} "
                f"comparisons={len(judge.history)} api_attempts={judge.api_attempts} "
                f"cache_hits={judge.cache_hits} fallbacks={judge.fallbacks} output={output}"
            )
    finally:
        store.close()
    print(
        f"pairwise calls: expected_max={expected_total} actual_attempts={actual_total} "
        f"cache_hits={cache_total} fallbacks={fallback_total}"
    )
    return {"expected_max": expected_total, "actual": actual_total, "fallbacks": fallback_total}


def validate_prediction_file(path: Path, truth_path: Path) -> None:
    candidates = read_candidates(truth_path)
    fields, rows = read_csv(path)
    required = {"assay", "mutant", "rank", "model", "response", "reasoning", "input_path", "usage_json"}
    if not required <= set(fields):
        raise PipelineError(f"{path} missing output columns: {sorted(required - set(fields))}")
    ranking = [row["mutant"].strip() for row in sorted(rows, key=lambda item: int(item["rank"]))]
    validate_permutation(candidates, ranking)
    expected_assay = truth_path.stem
    if any(row["assay"] != expected_assay for row in rows):
        raise PipelineError(f"{path} assay values must equal filename stem {expected_assay}")


def evaluation_preflight(model: str) -> list[Path]:
    selected = load_prepared()
    if len(selected) != 5:
        raise PipelineError(f"evaluation requires exactly five assays, found {len(selected)}")
    truth_files = sorted((FILTERED_ROOT / "norm_data").glob("*.csv"))
    prediction_dir = RESULTS_ROOT / model_slug(model) / SETTING / "norm_data"
    prediction_files = sorted(prediction_dir.glob("*.csv")) if prediction_dir.is_dir() else []
    expected_names = sorted(Path(row["DMS_filename"]).name for row in selected)
    if [path.name for path in truth_files] != expected_names:
        raise PipelineError("filtered ground-truth filenames do not exactly match the five selected assays")
    if [path.name for path in prediction_files] != expected_names:
        raise PipelineError("prediction filenames do not exactly match filtered ground truth")
    for prediction, truth in zip(prediction_files, truth_files):
        validate_prediction_file(prediction, truth)
    return prediction_files


def run_evaluate(args: argparse.Namespace) -> Path:
    evaluation_preflight(args.model)
    if args.dry_run:
        print("evaluation dry run: five complete prediction/ground-truth pairs validated")
        return RESULTS_ROOT / model_slug(args.model) / SETTING / "evaluation"
    if not args.execute:
        raise PipelineError("evaluation writes result artifacts; pass --execute")
    environment = os.environ.copy()
    environment.update(
        {
            "MODEL": model_slug(args.model),
            "SETTING": SETTING,
            "RESULTS_SOURCE": "llm",
            "RESULTS_ROOT": str(RESULTS_ROOT),
            "GROUND_TRUTH_DIR": str(EXPERIMENT_ROOT / "filtered_ground_truth"),
            "PYTHON_BIN": sys.executable,
        }
    )
    subprocess.run(["bash", "code/evaluation/run_evaluate.sh"], cwd=REPO_ROOT, env=environment, check=True)
    output = RESULTS_ROOT / model_slug(args.model) / SETTING / "evaluation"
    summary_path = output / "summary_metrics.json"
    with summary_path.open(encoding="utf-8") as handle:
        summary = json.load(handle)
    quality, problems = summary.get("quality", {}), summary.get("problem_assays", {})
    expected_empty = ("missing_assays", "unknown_assays", "assays_with_incomplete_candidate_ranking")
    for key in expected_empty:
        if quality.get(key) != 0 or problems.get(key):
            raise PipelineError(f"evaluator reported {key}: {problems.get(key)}")
    if summary.get("num_assays") != 5 or summary.get("num_queries") != 5:
        raise PipelineError("evaluator did not report num_assays=num_queries=5")
    print(f"evaluation verified: {summary_path}")
    return output


def status(args: argparse.Namespace) -> None:
    if not SELECTION_PATH.is_file():
        print("not prepared")
        return
    with SELECTION_PATH.open(encoding="utf-8") as handle:
        selection = json.load(handle)
    store = StateStore()
    try:
        for item in selection["assays"]:
            assay_id, count = item["assay_id"], item["candidate_count"]
            records = store.profiles_for(
                assay_id,
                state_model_id(args.provider, args.model),
            )
            successful = sum(record["status"] == "success" for record in records)
            output = RESULTS_ROOT / model_slug(args.model) / SETTING / "norm_data" / Path(item["DMS_filename"]).name
            print(f"{assay_id}: profiles={successful}/{count} ranking={'complete' if output.is_file() else 'missing'}")
    finally:
        store.close()


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=("prepare", "profile", "rank", "evaluate", "all", "status"))
    parser.add_argument(
        "--provider",
        choices=("deepinfra", "openai"),
        default=os.getenv("LLM_PROVIDER", "deepinfra"),
        help="API configuration to use (default: deepinfra)",
    )
    parser.add_argument(
        "--model",
        default=os.getenv("MODEL") or os.getenv("DEEPINFRA_MODEL", DEFAULT_DEEPINFRA_MODEL),
    )
    parser.add_argument("--num-workers", type=int, default=8)
    parser.add_argument("--retry-runs", type=int, default=2, help="additional attempts after the first call")
    parser.add_argument("--backoff-base", type=float, default=1.0, help=argparse.SUPPRESS)
    parser.add_argument("--assays", nargs="+", default=None)
    parser.add_argument("--max-assays", type=int, default=5)
    parser.add_argument("--max-candidates", type=int, default=None)
    parser.add_argument("--resume", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--execute", action="store_true")
    return parser


def validate_args(args: argparse.Namespace) -> None:
    if args.num_workers < 1:
        raise PipelineError("--num-workers must be positive")
    if args.retry_runs < 0:
        raise PipelineError("--retry-runs cannot be negative")
    if args.backoff_base < 0:
        raise PipelineError("--backoff-base cannot be negative")
    if args.dry_run and args.execute:
        raise PipelineError("--dry-run and --execute are mutually exclusive")


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        validate_args(args)
        if args.stage == "prepare":
            prepare(args)
        elif args.stage == "profile":
            run_profile(args)
        elif args.stage == "rank":
            run_rank(args)
        elif args.stage == "evaluate":
            run_evaluate(args)
        elif args.stage == "status":
            status(args)
        else:
            prepare(args)
            if not args.dry_run:
                run_profile(args)
                run_rank(args)
                run_evaluate(args)
        return 0
    except (PipelineError, OSError, sqlite3.Error, subprocess.CalledProcessError) as exc:
        parser.exit(2, f"error: {exc}\n")


if __name__ == "__main__":
    raise SystemExit(main())
