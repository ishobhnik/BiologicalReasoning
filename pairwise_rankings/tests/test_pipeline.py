from __future__ import annotations

import argparse
import csv
import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock


EXPERIMENT_ROOT = Path(__file__).resolve().parents[1]
if str(EXPERIMENT_ROOT) not in sys.path:
    sys.path.insert(0, str(EXPERIMENT_ROOT))

import pipeline
from prompts import build_pairwise_prompt, build_profile_prompt


EXPECTED_ASSAYS = [
    "MEGASCALE_processed_dataset2_3_1CSQ.pdb_protein_stability",
    "MEGASCALE_processed_dataset2_3_1F0M.pdb_protein_stability",
    "MEGASCALE_processed_dataset2_3_1O6X.pdb_protein_stability",
    "MEGASCALE_processed_dataset2_3_1PSE.pdb_protein_stability",
    "MEGASCALE_processed_dataset2_3_1QKH.pdb_protein_stability",
]


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def namespace(**overrides):
    values = {
        "model": "mock-model",
        "provider": "deepinfra",
        "resume": True,
        "retry_runs": 0,
        "backoff_base": 0.0,
    }
    values.update(overrides)
    return argparse.Namespace(**values)


class FakeCaller:
    def __init__(self, responses):
        self.responses = list(responses)
        self.calls = 0

    def __call__(self, prompt: str) -> pipeline.Completion:
        self.calls += 1
        value = self.responses.pop(0)
        if isinstance(value, Exception):
            raise value
        return pipeline.Completion(value, {"total_tokens": 17})


class PipelineTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = pipeline.read_assay_rows()
        cls.by_id = {row["assay_id"]: row for row in cls.rows}

    def test_stability_filter_excludes_proxies_and_includes_direct_assays(self):
        self.assertFalse(
            pipeline.is_stability_assay(
                self.by_id["FLAB_expression_adams2017measuring_4420-fluorescein_exp_er"]
            )
        )
        for assay_id in EXPECTED_ASSAYS:
            self.assertTrue(pipeline.is_stability_assay(self.by_id[assay_id]))

    def test_deterministic_five_assay_selection(self):
        first = pipeline.select_assays(self.rows)
        second = pipeline.select_assays(list(reversed(self.rows)))
        self.assertEqual([row["assay_id"] for row in first], EXPECTED_ASSAYS)
        self.assertEqual([row["assay_id"] for row in second], EXPECTED_ASSAYS)
        self.assertTrue(
            pipeline.DEFAULT_EXCLUDED_ASSAYS.isdisjoint(
                {row["assay_id"] for row in first}
            )
        )

    def test_deepinfra_configuration_and_model_slug(self):
        with mock.patch.dict(
            "os.environ",
            {"DEEPINFRA_API_KEY": "test-key"},
            clear=True,
        ):
            base_url, api_key, timeout = pipeline.resolve_api_config("deepinfra")
        self.assertEqual(base_url, "https://api.deepinfra.com/v1/openai")
        self.assertEqual(api_key, "test-key")
        self.assertEqual(timeout, 300.0)
        self.assertEqual(pipeline.model_slug("openai/gpt-oss-120b"), "openai--gpt-oss-120b")
        self.assertEqual(
            pipeline.state_model_id("deepinfra", "openai/gpt-oss-120b"),
            "deepinfra::openai/gpt-oss-120b",
        )

    def test_prompt_construction_has_one_profile_candidate_and_two_judge_candidates(self):
        row = self.by_id[EXPECTED_ASSAYS[0]]
        prompt = build_profile_prompt(row, "A1V+B2C")
        self.assertIn(row["wildtype_sequence"], prompt)
        self.assertEqual(prompt.count("A1V+B2C"), 1)
        self.assertNotIn("DMS_score", prompt)
        pair = build_pairwise_prompt(row, "A1V", "First profile.", "B2C", "Second profile.")
        self.assertIn("Candidate A:\nA1V", pair)
        self.assertIn("Candidate B:\nB2C", pair)
        self.assertNotIn(row["wildtype_sequence"], pair)

    def test_profile_json_validation(self):
        valid = json.dumps(
            {
                "profile": "Packing is improved. The changes are approximately independent. Stability is likely preserved.",
                "stability_score": 7,
            }
        )
        self.assertEqual(pipeline.validate_profile_response(valid)[1], 7)
        invalid_cases = [
            '{"profile":"Only one sentence.","stability_score":7}',
            '{"profile":"One. Two. Three.","stability_score":11}',
            '{"profile":"One. Two. Three.","stability_score":7.5}',
        ]
        for value in invalid_cases:
            with self.assertRaises(ValueError):
                pipeline.validate_profile_response(value)

    def test_pairwise_winner_validation(self):
        raw = '{"reasoning":"A packs better.","winner":"A1V"}'
        self.assertEqual(pipeline.validate_pairwise_response(raw, "A1V", "B2C")[1], "A1V")
        with self.assertRaises(ValueError):
            pipeline.validate_pairwise_response(
                '{"reasoning":"unclear","winner":"tie"}', "A1V", "B2C"
            )

    def test_comparison_cache_key_is_symmetric_and_profile_sensitive(self):
        forward = pipeline.comparison_cache_key("assay", "model", "A", "pa", "B", "pb")
        reverse = pipeline.comparison_cache_key("assay", "model", "B", "pb", "A", "pa")
        changed = pipeline.comparison_cache_key("assay", "model", "A", "changed", "B", "pb")
        self.assertEqual(forward, reverse)
        self.assertNotEqual(forward, changed)

    def test_merge_sort_permutation_and_stable_fallback(self):
        items = ["c", "a", "b", "d"]
        ranking = pipeline.merge_sort(items, lambda left, right: left if left < right else right)
        pipeline.validate_permutation(items, ranking)
        self.assertEqual(ranking, sorted(items))
        fallback_ranking = pipeline.merge_sort(items, lambda left, right: left)
        self.assertEqual(fallback_ranking, items)

    def test_resume_skips_successful_profile(self):
        response = json.dumps(
            {
                "profile": "Packing is acceptable. Epistasis is limited. Stability is likely preserved.",
                "stability_score": 6,
            }
        )
        with tempfile.TemporaryDirectory(dir=EXPERIMENT_ROOT / "tests") as temporary:
            store = pipeline.StateStore(Path(temporary) / "state.sqlite3")
            caller = FakeCaller([response])
            row = self.by_id[EXPECTED_ASSAYS[0]]
            try:
                first = pipeline.profile_one(store, row, "input.csv", "A1V+B2C", namespace(), caller)
                second = pipeline.profile_one(store, row, "input.csv", "A1V+B2C", namespace(), caller)
            finally:
                store.close()
            self.assertTrue(first[1])
            self.assertEqual(second[2], 0)
            self.assertEqual(caller.calls, 1)

    def test_evaluator_csv_generation_and_filename_stem_assay_id(self):
        row = dict(self.by_id[EXPECTED_ASSAYS[0]])
        row["DMS_filename"] = "norm_data/example_random_multi.csv"
        candidates = ["A1V", "B2C"]
        records = {
            candidate: {"usage_json": "{}", "profile": "One. Two. Three."}
            for candidate in candidates
        }
        with tempfile.TemporaryDirectory(dir=EXPERIMENT_ROOT / "tests") as temporary:
            old_root = pipeline.RESULTS_ROOT
            pipeline.RESULTS_ROOT = Path(temporary) / "results"
            try:
                output = pipeline.write_prediction_csv(
                    row,
                    candidates,
                    list(reversed(candidates)),
                    records,
                    "mock-model",
                    Path(temporary) / "history.jsonl",
                )
                fieldnames, rows = pipeline.read_csv(output)
                pipeline.validate_prediction_file(
                    output,
                    self._write_truth(Path(temporary) / "example_random_multi.csv", candidates),
                )
            finally:
                pipeline.RESULTS_ROOT = old_root
        self.assertIn("response", fieldnames)
        self.assertEqual(len(rows), 2)
        self.assertTrue(all(item["assay"] == "example_random_multi" for item in rows))
        self.assertTrue(rows[0]["response"])
        self.assertFalse(rows[1]["response"])

    @staticmethod
    def _write_truth(path: Path, candidates):
        with path.open("w", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=("mutant", "DMS_score"))
            writer.writeheader()
            for index, candidate in enumerate(candidates):
                writer.writerow({"mutant": candidate, "DMS_score": index})
        return path

    def test_rejects_missing_duplicated_and_invented_candidates(self):
        with self.assertRaises(pipeline.PipelineError):
            pipeline.validate_permutation(["A", "B"], ["A"])
        with self.assertRaises(pipeline.PipelineError):
            pipeline.validate_permutation(["A", "B"], ["A", "A"])
        with self.assertRaises(pipeline.PipelineError):
            pipeline.validate_permutation(["A", "B"], ["A", "C"])

    def test_source_benchmark_and_existing_results_are_not_modified(self):
        source_files = [pipeline.SOURCE_ASSAY_CSV, pipeline.candidate_path(self.by_id[EXPECTED_ASSAYS[0]])]
        result_files = list((pipeline.REPO_ROOT / "code" / "llm" / "results").rglob("*.csv"))
        watched = source_files + result_files[:1]
        before = {path: digest(path) for path in watched}
        for path in source_files:
            pipeline.read_csv(path)
        with tempfile.TemporaryDirectory(dir=EXPERIMENT_ROOT / "tests") as temporary:
            pipeline.copy_candidate_subset(source_files[1], Path(temporary) / source_files[1].name, 2)
        after = {path: digest(path) for path in watched}
        self.assertEqual(before, after)


if __name__ == "__main__":
    unittest.main()
