# Biomni T2 — Consolidated Report for the Thirty-Query Snapshot

Run: `t2_full_20261021_223631`  
Report consolidated: 23 October 2026  
Snapshot source: `t2_full_20261021_223631_updated_20261022.zip`

## Executive assessment

This is the earlier, non-thinking run: **30 audited queries**, not the later 74-query thinking run. The original 21-query snapshot is contained within these 30 queries and must not be added again. Twenty-seven queries produce predictions, 24 have full candidate coverage, three are partial and three have no predictions. Index 30 is an additional unfinished trace and is excluded from the completed-query denominator.

On the 27 output-bearing queries, Biomni achieves Spearman **0.0671**, NDCG **0.7885**, NMS@5 **0.7247**, and Recall@5 **0.2222**. All exceed analytical random expectation, but NDCG and NMS@5 margins are small. The paired PLM results and full-coverage sensitivity are reported below. No significance or causal claim is established.

The key gaps are missing dependencies/model configuration, service failures, generated-code/interface errors, and mismatch between internally checked rankings and final output. An error can be recovered; a full ranking can still be inaccurate. Execution completion, raw-answer validity, full candidate coverage and benchmark performance must be reported separately.

## Configuration and interpretation boundaries

The source audit records DeepSeek-V4-Pro with `max_tokens=24576` and **`deepseek_thinking=False`**. Reasoning-effort/type fields exist in configuration but do not override the disabled thinking flag. Temperature is recorded as Biomni default. No nonempty separate provider reasoning field was captured in the 536 recorded API choices; this limits analysis to visible assistant text, generated code, observations and artifacts. Absence of returned reasoning fields does not establish absence of internal reasoning.

This report consolidates existing analyses; it does not rerun inference or modify results. It uses strict evaluation on explicit ground-truth subsets without lenient query filling. Source outputs have already passed candidate, rank and parser/filter consistency checks in the prior analysis. The counts and total saved rows were checked again during consolidation.

## Reading guide

1. Snapshot scope and completion
2. Evaluation protocol and output integrity
3. All-output and full-coverage benchmark results
4. Change from the original 21-query snapshot
5. Shared execution failures
6. Visible reasoning, fallback and output fidelity
7. Limitations, software priorities and reproducibility

## Snapshot scope and completion

Updated 22 October 2026 from `t2_full_20261021_223631_updated_20261022.zip`. The original 21 audit records are unchanged; nine completed attempts (21–29) are added. This is one cumulative run, with no duplicate counting. Index 30 remains in progress without a query-end event and is excluded from completed-attempt counts. This remains a partial snapshot of the 74-query task.

Execution diagnostics cover all **30 attempts**. Primary evaluation includes **all 27 output-bearing queries**, with no assay-type exclusion. Full-coverage sensitivity includes **24 queries**. There are 24 complete rankings (80%), three incomplete rankings (10%), and three empty timeouts (10%); output rate is 90%. Empty indices 2, 7, and 13 receive no invented predictions or numeric ranking penalties. No inference was rerun or predictions repaired.

## Evaluation protocol and integrity

All 1,633 saved rows are legal and unique, with contiguous ranks. Audit counts and source candidate counts match; the archived parser plus closed-set filter reproduces every saved ranking. All audited traces contain valid JSONL and a query-end record. Sequence continuity has one exception described below. There are four strict JSON diagnostic failures, including one recovered output-bearing response. Tool-error markers occur in 26/30 attempts. No output-token-limit termination is recorded. Elapsed times total 11,503.65 seconds; earlier overruns mean an exact 600-second wall-time guarantee is not demonstrated.

The existing evaluator uses strict=True on copied ground-truth subsets. Copied assay IDs receive the required _random_multi suffix; candidate strings and order are preserved. Strict mode requires at least min(5, candidate count) predictions, not full coverage. Missing tails receive the existing deterministic handling for Spearman and zero relevance at missing NDCG positions; top-five metrics use supplied selections. Incomplete rankings remain in the primary analysis.

Queries receive equal weight. Analytical random expectations use evaluator tie handling. Archived PLMs are reevaluated on identical cohorts; checkpoint provenance is not independently verified. NMS@5 is the best normalized experimental score among five selections, not accuracy or mean selected quality. Recall@5 uses tie-inclusive experimental top-five membership.

## Primary results: all 27 output-bearing queries

| Model | Queries | spearman | NDCG | NMS@5 | Recall@5 |
|---|---|---|---|---|---|
| Biomni | 27 | 0.0671 | 0.7885 | 0.7247 | 0.2222 |
| Random expectation | 27 | 0.0000 | 0.7857 | 0.7224 | 0.1833 |
| ESM2 | 27 | 0.0906 | 0.8095 | 0.8014 | 0.2741 |
| ProGen2 | 27 | 0.0579 | 0.8161 | 0.8064 | 0.2444 |
| ProSST | 27 | 0.0811 | 0.8173 | 0.7836 | 0.2741 |
| VenusREM | 27 | 0.0809 | 0.8193 | 0.8067 | 0.2889 |

Biomni now exceeds analytical random expectation on all four means, with small margins on NDCG and NMS@5. All four PLMs exceed Biomni on NDCG and both top-five metrics. ESM2, ProSST, and VenusREM exceed Biomni on Spearman; ProGen2 is lower. The earlier below-random conclusion is superseded for this expanded cohort. These are descriptive comparisons, not significance or causal claims. Improved aggregate scores reflect a changed query composition and do not establish learning or a runner improvement.

## Full-coverage sensitivity: 24 queries

| Model | Queries | spearman | NDCG | NMS@5 | Recall@5 |
|---|---|---|---|---|---|
| Biomni | 24 | 0.0842 | 0.7878 | 0.7048 | 0.2250 |
| Random expectation | 24 | 0.0000 | 0.7714 | 0.7104 | 0.2000 |
| ESM2 | 24 | 0.0848 | 0.7974 | 0.7911 | 0.2917 |
| ProGen2 | 24 | 0.0566 | 0.8050 | 0.7980 | 0.2500 |
| ProSST | 24 | 0.0865 | 0.8072 | 0.7691 | 0.2917 |
| VenusREM | 24 | 0.0879 | 0.8093 | 0.7951 | 0.3083 |

This changes cohort composition and does not estimate the benefit of repairing incomplete outputs. Excluding empty outputs also selects for answer production; interpret quality alongside the execution rates.

## Change from the first snapshot

| Metric | Earlier 18 outputs | Combined 27 outputs |
|---|---|---|
| spearman | 0.0330 | 0.0671 |
| NDCG | 0.7543 | 0.7885 |
| NMS@5 | 0.6491 | 0.7247 |
| Recall@5 | 0.1556 | 0.2222 |

All nine additions have full candidate coverage. Incomplete-output and empty-timeout counts are unchanged.

## Shared execution findings

| Category | Queries / 30 | Events | Queries with repeats |
|---|---|---|---|
| biopython_compatibility | 1 | 2 | 1 |
| attribute_interface_error | 1 | 1 | 0 |
| empty_file_path | 2 | 2 | 0 |
| relative_import_error | 1 | 1 | 0 |
| tensor_dimension_error | 1 | 1 | 0 |
| ambiguous_model_fragment | 1 | 2 | 1 |
| noncallable_model | 1 | 1 | 0 |
| missing_pdf_dependency | 16 | 27 | 7 |
| missing_model_environment | 10 | 11 | 1 |
| disorder_service_timeout | 10 | 10 | 0 |
| return_type_slicing_error | 6 | 6 | 0 |
| tool_keyword_mismatch | 1 | 1 | 0 |
| generated_code_syntax_error | 1 | 1 | 0 |
| undefined_variable | 1 | 1 | 0 |

Categories overlap. Every observation matching the reported-error detector is categorized; the detector is not guaranteed to capture every possible error. `shared_failure_evidence.csv` provides query indices, rounds, trace paths, and line numbers.

New classes occur at index 21 (two missing Bio.Data.SCOPData errors and a standard_aa attribute error), 22 (empty file path and relative import without parent package), 24 (tensor dimension indexing), 28 (ambiguous model fragment), and 29 (noncallable Model object). These are observed messages, not independently verified root causes. All nine new attempts ultimately produce full rankings.

Missing PyPDF2 affects 16 queries with 27 events and repeats within seven queries; 14 affected queries still produce full rankings. Missing model-path configuration affects ten queries with 11 events. Package compatibility, configuration, remote timeouts, and interface errors require distinct handling. Reported errors alone do not establish their effect on predictive quality.

## Protocol, output fidelity, and reasoning evidence

There are 536 recorded API choices and 0 nonempty separate reasoning fields. Analysis concerns recorded assistant text, code, observations, and artifacts. There are 48 responses across 10 queries lacking both expected action tags; affected indices are [0, 1, 6, 11, 12, 14, 19, 23, 27, 28]. The added traces contribute 16 such responses across indices 23, 27, and 28. Missing tags do not imply empty text. Sources of protocol deviations cannot be distinguished from these records alone.

The earlier output-fidelity examples persist: index 3 internally checks 100 unique candidates but saves 96 legal candidates. Its artifact precedes later tie handling and is not treated as the final intended order. Index 19 changes 58 positions relative to its final artifact, preserving its top-five set. These two comparisons are not an exhaustive artifact audit. Index 0 has nested solution tags and duplicate/outside-set entries; the parser recovers 84 legal candidates. Incomplete indices remain 0, 3, and 4, missing 16, 4, and 24 candidates respectively.

Index 18 explicitly uses an agent-authored best-effort heuristic fallback after tool errors. This differs from runner-generated candidate filling, whose item count remains zero. Fallback prevalence is not exhaustively established.

Assistant assertions about outages must remain separate from tool observations. Earlier BLAST success and a later disorder timeout at index 6 do not establish a permanent global outage. Index 0's assistant-authored imitation of an execution error is not an independent runner observation.

Biological plausibility and agreement between internal scoring methods are not independent experimental validation. Contrasting earlier cases remain: index 14 recovers after errors with strong top-five retrieval, while index 20 emits a full ranking without reported tool-error observations yet has negative correlation. These examples do not establish a causal effect of any particular reasoning strategy.

## Software follow-up

Validate and serialize the same final ranking object, recording hashes across output boundaries. Preflight imports, model configuration, and return schemas; avoid repeating deterministic errors without a state change. Bound protocol retries and distinguish assistant status text from observations. Record completion, output integrity, heuristic fallback status, and experimental quality separately. No runner changes were applied.


## Additional timeout interpretation

All three empty audited outputs (indices 2, 7 and 13) end with an execution-start event without a matching observation. This localizes interruption to outstanding execution, but does not identify whether the underlying stall was computation, I/O, a tool subprocess or another cause. No output-token-limit termination is recorded. These zero-output cases are excluded from ranking metrics and retained in the operational denominator; their absence must remain visible alongside the 90% output rate.

## Biological reasoning: strengths, gaps and contrasting evidence

Visible records show attempts to obtain model, structural, literature and sequence-context evidence. Those are useful strategies when the evidence is returned, applicable and actually used. A proposed tool call is not evidence of a completed computation, and retrieved metadata is not proof that structural information influenced the ranking.

The recurring reasoning gaps are: insufficient justification for mapping a generic sequence/model score to a particular assay; biological plausibility treated as stronger evidence than it is; failure to distinguish planned computations from completed ones; and uncertainty about whether the final answer preserves the calculated ranking. These are qualitative evidence gaps, not a complete annotation of every biological claim.

Index 14 illustrates recovery with strong top-five retrieval after reported errors. Index 20 produces a complete ranking without reported tool-error observations but has negative correlation. Index 18 explicitly switches to agent-authored best-effort heuristic reasoning after errors. These cases show why recovered execution, fallback status and prediction quality need separate labels. They do not establish the causal effect of any biological strategy. Detailed locations remain in the evidence CSVs.

No residue-level design recommendations or inferred experimental mechanisms are made. Agreement among internal scoring methods is not independent experimental validation. Statements about a global network outage are not supported merely by one remote-service failure.

## Comparison with the later thinking run

Do not interpret the difference between this snapshot's Spearman 0.0671 and the later thinking run's 0.2139 as the effect of thinking. The query cohorts, dependencies, resources, timeouts and output-integrity conditions differ. A defensible comparison needs the same query subset, declared attempt-selection rule and controlled configurations. No matched causal comparison is performed here.

The later run's mixed CSV/audit integrity findings must not be imported into this snapshot. Here, the 30 audited query indices are unique and saved rankings match the archived parser/filter. There is a separate trace-boundary anomaly at index 21, described above: one restarted segment does not equal two completed audited queries.
