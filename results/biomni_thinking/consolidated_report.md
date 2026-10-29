# Biomni Thinking on PFArena T2 — Consolidated Analysis

Run: `t2_thinking_20261022_213632_pid1391388`  
Analysis date: 23 October 2026

This document consolidates the performance, shared-failure, biological-reasoning and overview reports. Original reports and evidence files remain unchanged. Reported results are provisional audit reconstructions, not certified scores of the mixed raw prediction CSV.

## Contents

1. Executive assessment
2. Configuration and evaluation protocol
3. Completion and valid-output results
4. Performance and output integrity
5. Shared execution failures
6. Biological reasoning and contrasting cases
7. Priority gaps and next review
8. Source reports and evidence

## 1. Executive assessment

The run provides useful exploratory evidence, but cannot support a certified single-pass benchmark claim. All 74 indices were attempted; 70 have audited predictions, 55 cover every candidate, 15 are partial and four have none. The main audit reconstruction beats random expectation on all four metrics. It does not dominate the paired PLM baselines, and resource failures plus mixed output files confound interpretation.

## 2. Configuration and evaluation protocol

The archive contains 2,111 API choices; 2,096 contain nonempty reasoning fields. This verifies captured reasoning beyond a command-line flag. Total reported usage across archived responses is 38,543,161 tokens, including repeated/unmatched attempts; it must not be presented as cost of one clean 74-query run.

Recorded configuration: DeepSeek-V4-Pro through DeepInfra Custom endpoint; thinking enabled, high effort; 24,576 max tokens; tool retriever enabled; 40 maximum tool rounds with tool use required; 1,800-second query timeout; no GPU dispatcher; pre-downloaded datalake path configured. Availability alone does not prove datalake usage. Default configuration banners are not authoritative override records.

The primary selection uses the first recorded audit per query. Latest-audited results are a sensitivity analysis. Every query with predictions is included, including partial rankings; only zero-prediction queries are excluded. Strict evaluation uses the matching local ground-truth subset without `--lenient`. No best-scoring attempt selection or substitution of an internal ranking is used. Full coverage and raw-output validity are assessed separately.

## 3. Completion and valid-output results

| Output category, first audited selection | Queries | Spearman | NDCG | NMS@5 | Recall@5 |
|---|---:|---:|---:|---:|---:|
| Any saved predictions | 70 | 0.2139 | 0.8514 | 0.7813 | 0.1800 |
| Full candidate coverage after filtering | 55 | 0.2477 | 0.8619 | 0.7926 | 0.1927 |
| Valid raw permutation | 51 | 0.2614 | 0.8614 | 0.8016 | 0.2039 |
| Partial candidate coverage | 15 | 0.0897 | 0.8127 | 0.7397 | 0.1333 |
| Malformed raw output with saved predictions | 19 | 0.0862 | 0.8246 | 0.7268 | 0.1158 |

These categories overlap and must not be summed. A valid raw permutation contains every candidate exactly once. Four malformed raw answers recover full coverage after existing filtering, explaining the difference between 51 and 55. Four of 74 queries have no audited predictions: indices 48, 49, 52 and 60. Completed execution, raw validity, coverage and benchmark quality are distinct outcomes.

## 4. Performance and output integrity

### Provenance and selection

There are 86 audit records, including repeat records for indices 62–73. Traces contain 141 starts and 140 ends; 53 ends have no exact matching audit response/error pair. A trace file is a container of multiple attempts, not one independent experiment. The CSV has 7,904 rows versus 7,008 accounted for by the audit; 11 assay counts differ and one identifier is truncated. These differences cannot be fixed by dropping duplicate variant identifiers across the whole CSV, because ranks from different attempts would then be mixed.

For index 8, trace starts occur at 17:43:52, 17:46:41 and 17:48:47 UTC on 22 October, before the first recorded end at 17:53:53. This establishes overlapping recorded activity for the same query path; multiple processes and/or interrupted/restarted contexts are plausible. The archive is insufficient to identify all writer PIDs. More than one console completion is present. Therefore the output-integrity issue is separate from biological prediction quality.

The four zero-prediction audit queries are 48, 49, 52 and 60. Three record OpenAI-compatible API timeouts; index 52 records a 1,800-second query timeout. Some archived trace attempts may have different outcomes; those do not overwrite the declared audit selection.

### Strict evaluation and sensitivity

The ground-truth subset includes every selected query with predictions, including partial rankings. Strict evaluation confirms legal identifiers and sufficient top-k output. Strict mode does not require every candidate to be ranked. Full-candidate coverage is explicitly audited separately. Missing candidates retain the existing evaluator treatment. Metrics are macro means across queries, rather than pooled mutation rows.

| cohort | model | n | spearman | NDCG | NMS@5 | Recall@5 |
|---|---|---|---|---|---|---|
| first_audited/available | Biomni audit reconstruction | 70 | 0.2139 | 0.8514 | 0.7813 | 0.1800 |
| first_audited/available | Random expectation | 70 | 0.0000 | 0.8213 | 0.7055 | 0.1072 |
| first_audited/available | ESM2 | 70 | 0.2411 | 0.8590 | 0.7799 | 0.1886 |
| first_audited/available | ProGen2 | 70 | 0.1325 | 0.8529 | 0.7894 | 0.1800 |
| first_audited/available | ProSST | 70 | 0.2642 | 0.8609 | 0.7792 | 0.2086 |
| first_audited/available | VenusREM | 70 | 0.2670 | 0.8638 | 0.7978 | 0.2171 |
| first_audited/full_coverage | Biomni audit reconstruction | 55 | 0.2477 | 0.8619 | 0.7926 | 0.1927 |
| first_audited/full_coverage | Random expectation | 55 | 0.0000 | 0.8247 | 0.7156 | 0.1228 |
| latest_audited/available | Biomni audit reconstruction | 70 | 0.2209 | 0.8519 | 0.7772 | 0.1714 |
| latest_audited/available | Random expectation | 70 | 0.0000 | 0.8213 | 0.7055 | 0.1072 |
| latest_audited/available | ESM2 | 70 | 0.2411 | 0.8590 | 0.7799 | 0.1886 |
| latest_audited/available | ProGen2 | 70 | 0.1325 | 0.8529 | 0.7894 | 0.1800 |
| latest_audited/available | ProSST | 70 | 0.2642 | 0.8609 | 0.7792 | 0.2086 |
| latest_audited/available | VenusREM | 70 | 0.2670 | 0.8638 | 0.7978 | 0.2171 |
| latest_audited/full_coverage | Biomni audit reconstruction | 55 | 0.2546 | 0.8647 | 0.7920 | 0.1891 |
| latest_audited/full_coverage | Random expectation | 55 | 0.0000 | 0.8270 | 0.7169 | 0.1228 |

The first-audited 70-query reconstruction has 5,823 ranked rows; the latest has 5,816. First/latest Spearman differs by approximately 0.0071, while Recall@5 decreases from 0.1800 to 0.1714. This sensitivity is modest in the aggregate but does not establish per-query equivalence. Selecting the best of repeated attempts would introduce a different evaluation protocol.

Among the 70 scored queries, 17 have negative Spearman and 30 have zero Recall@5. Thus the positive average does not mean consistent success across assays. Median recorded query duration across the 74 first-audited records is 485.2 seconds. Recorded elapsed values do not include every unmatched attempt and cannot be summed to obtain the true wall-clock cost of overlapping activity.

### Coverage and output-quality subgroups

| group | n | spearman | NDCG | NMS@5 | Recall@5 |
|---|---|---|---|---|---|
| all_scored | 70 | 0.2139 | 0.8514 | 0.7813 | 0.1800 |
| full_coverage | 55 | 0.2477 | 0.8619 | 0.7926 | 0.1927 |
| partial_coverage | 15 | 0.0897 | 0.8127 | 0.7397 | 0.1333 |
| raw_valid | 51 | 0.2614 | 0.8614 | 0.8016 | 0.2039 |
| raw_malformed | 19 | 0.0862 | 0.8246 | 0.7268 | 0.1158 |
| OOM_any_archived_attempt | 34 | 0.2892 | 0.8921 | 0.8144 | 0.1824 |
| no_OOM_marker | 36 | 0.1427 | 0.8129 | 0.7500 | 0.1778 |

OOM subgroups mean that the query has an OOM marker in any archived attempt. They cannot be interpreted as the failure status of the specific scored audit attempt. Likewise, full/partial coverage is an outcome, not a randomized treatment. Subgroup differences are descriptive and do not establish that a failure caused a score change.

### Uncertainty and limitations

| metric | mean | low | high |
|---|---|---|---|
| spearman | 0.2139 | 0.1413 | 0.2861 |
| NDCG | 0.8514 | 0.8226 | 0.8790 |
| NMS@5 | 0.7813 | 0.7246 | 0.8332 |
| Recall@5 | 0.1800 | 0.1371 | 0.2257 |

These are deterministic-seed, 10,000-resample percentile intervals over the 70 query-level metric vectors. Related assays may be dependent, so these are descriptive intervals rather than rigorous uncertainty estimates for independent proteins. They exclude uncertainty from repeated LLM runs, model/provider drift, missing outputs and source-file contamination. No significance claim is made.

The historical 21-query report uses a different cohort and configuration. Its mean cannot demonstrate a causal benefit of thinking. A fair thinking comparison needs matched queries, model, prompt, dependencies, resource budget, timeout, data access and attempt-selection rules. Local ground truth was used; the archive lacks server ground-truth hashes. Benchmark scores cannot establish physical mechanism or experimentally validated benefit.

## 5. Shared execution failures

### Scope

Counts below scan observation events across all archived attempts. A query is counted once per category, even when it failed repeatedly. Categories overlap and are not additive. A detected error may have been caught and recovered. Resource-availability messages are not necessarily attempted tool failures. Detailed evidence is in tool_failure_evidence.csv and trace_integrity.csv.

| category | queries | observations |
|---|---|---|
| cuda_out_of_memory | 38 | 53 |
| missing_dependency | 13 | 18 |
| missing_model_path | 25 | 27 |
| import_interface | 2 | 2 |
| keyword_interface | 1 | 1 |
| return_type_or_index | 6 | 6 |
| http_failure | 5 | 5 |
| remote_service_timeout | 5 | 5 |
| python_exception | 55 | 116 |

### 1. GPU memory exhaustion

There are 53 OOM observations in 38 unique query traces, beginning as early as index 10 in the full archive. Thus it is inaccurate to describe the issue as confined to the last few assays. Failing a small allocation when almost no VRAM remains is consistent with cumulative model allocations, overlapping workers, another process, or some combination. It does not by itself establish a memory leak. The archive contains 785 from_pretrained calls in generated execution blocks; this includes model and tokenizer loading and repeated failed attempts, not that many resident models.

Inspect model ownership, live-process VRAM, and worker lifetime before changing batch sizes. Repeated initialization and retries are evidence of redundant work, not proof that all failures have the same cause. Clearing a cache cannot free tensors still referenced by a live model. A CPU fallback is meaningful only if observed computation completes. Never classify an answer as ESM-backed solely because ESM was loaded or requested.

### 2. Missing packages versus incorrect interfaces

| module | observations |
|---|---|
| scholarly | 9 |
| anthropic | 2 |
| biotite | 2 |
| biomni.tool.protocols | 1 |
| biomni.tool.protein | 1 |
| biomni.tool.esm | 1 |
| biomni.tool.alphafold | 1 |
| anarci | 1 |
| abnumber | 1 |
| gget | 1 |
| biopandas | 1 |
| parse | 1 |

scholarly recurs most often. Other missing dependencies are task-specific. However, biomni.tool.protein, biomni.tool.esm, biomni.tool.alphafold and biomni.tool.protocols are import paths generated by the agent; installing similarly named packages is not an appropriate general fix. Validate the installed tool catalog and callable signature. Wrong keywords and unexpected return types similarly require correct invocation, not more data downloads.

Do not equate an unset ESM1v environment variable with absence of every usable checkpoint. In the index 14 trace, observations at lines 56 and 66 report successful ESM1v loading/scoring after discovery of local files; line 61 shows a failed relative checkpoint path in between. This is a resource-discovery/path-resolution problem in at least that example, rather than proof that all weights were missing.

Prepare dependencies in a separate documented environment, verify imports and representative nonbenchmark I/O, and avoid changing them midway through a comparison. ESM1v needs compatible model resources in addition to Python imports. Optional model availability should be explicit in the tool description rather than discovered through repeated failed attempts.

### 3. External services, identifiers and timeouts

HTTP failures, remote service timeouts and model-provider timeouts are distinct. Invalid identifiers should not be retried unchanged as network outages. The AlphaFold guard is a documented runner modification; enabling it does not create missing structures. Service errors must retain status, identifier class and retryability. A single endpoint failure does not establish that all network access is unavailable.

The three audited API timeouts and one query timeout produced no saved predictions. Other timeouts may have been recovered. Query timeout, request timeout and total run runtime are different controls. Full datalake availability cannot remedy API latency, malformed tool calls, unavailable model weights or CUDA memory exhaustion.

### 4. Final answer corruption and parser recovery

Nineteen of the 70 first-audited prediction outputs are malformed raw permutations; eighteen in the latest selection. Some contain duplicates or outside candidates while still covering every legal candidate after filtering. Others remain incomplete. Existing filtering reports zero runner-created fallback items, but this does not rule out agent-generated heuristic fallback. Internal ranking verification does not validate a subsequently transcribed final JSON answer.

Preserve the benchmark's current final-answer handling for the main experiment. Deterministic serialization or repair belongs in a separately labelled improved agent condition. Logging-only validation can flag discrepancies without altering the answer.

### 5. Run ownership and evidence integrity

This is the highest-priority reliability gap. Overlapping query starts, multiple end records and CSV/audit discrepancies make a single-pass interpretation untenable. An append-only trace protects prior text but does not preserve a clean mapping when multiple attempts share the same file. Query IDs are insufficient; every attempt needs a unique identity and output owner. The current line-count resume rule is unsafe once duplicates exist.

Suggested sequence: preserve the archive; establish exclusive output ownership; validate audit/CSV/trace joins; then address dependencies and memory lifecycle. Do not selectively rerun poor benchmark scores. If failures are rerun, predeclare the retry policy and retain both outcomes.

## 6. Biological reasoning and contrasting cases

### What this report measures

The archive exposes provider reasoning fields, agent-generated code and observations. These are observable records, not guaranteed faithful explanations of internal model computation. Reasoning verbosity is not a correctness measure. This report assesses method choice, biological assumptions, execution support and uncertainty, without recommending particular variants or changes to biological function.



Of 2,111 recorded API choices, 2,096 contain nonempty reasoning fields. This confirms reasoning was returned, but says nothing about correctness. There are 750 responses without an execute/solution tag. Such responses can add latency or repeated planning; they are not all failed requests. Automated feature counts are query-level matches across every archived attempt, not labels of a final successful method.

| category | queries |
|---|---|
| assay_specificity | 74 |
| language_model_proxy | 74 |
| structure_context | 65 |
| additive_approximation | 69 |
| model_unavailable_awareness | 50 |
| heuristic_reasoning | 54 |
| masked_scoring_discussion | 74 |
| validation_intent | 70 |
| dataset_leakage_language | 34 |
| epistasis_awareness | 66 |
| uncertainty_language | 69 |

### A. Repeated reasoning pattern

The recurring pattern is to identify a broad assay objective, propose protein-language-model scores, request structural or literature context, generate scoring code, recover from environment errors, and produce a closed-set ranking. This has useful components: using candidate identity constraints, checking mutation numbering, acknowledging approximate multi-mutation effects, and trying computational evidence instead of relying only on prose. Nevertheless, proposing a method is not evidence that it ran, and a printed numeric score is not a validated surrogate for the assay.

### B. Proxy scores are often treated as assay predictions

The reasoning frequently moves from sequence-model plausibility to expected stability, activity, binding or fluorescence. These are different measurements. A sequence plausibility proxy can be a useful baseline, but the trace needs a justified mapping to the assay and a clear statement of limits. Structural plausibility, evolutionary plausibility and the measured phenotype must not be treated as interchangeable.

Evidence needed for a stronger interpretation would include the exact scoring definition, direction of the assay, relevant sequence context and uncertainty about the proxy. It would not require revealing held-out measurements to the inference agent. Benchmark agreement can assess ranking utility; it cannot validate the proposed molecular explanation.

### C. Masked scoring, unmasked logits and terminology drift

The automated syntax screen finds mask-related scoring syntax in 67 query traces and logit code without local masking syntax in 55 query traces. These groups overlap because attempts can change method. Local syntax alone is insufficient: a helper may mask elsewhere, code may fail, or the block may only print diagnostics. These counts therefore identify review candidates, not a certified tally of incorrect algorithms.

Manual examples illustrate why code inspection is necessary. In index 0, lines 66 and 87 of trace.jsonl attempt to obtain logits from a base AutoModel; later lines 95 and 103 use a masked-language-model class and explicit masked inputs. This is a real interface repair visible in execution code. Index 28 has scoring blocks at lines 29, 49 and 57 using logits from tokenized sequences without an explicit masking operation in those blocks, while its reasoning discusses masked marginals or PLL. Those labels require scrutiny: reading probabilities at visible target residues is a different calculation from conditioning on a masked target. This report does not replace the resulting rankings.

Index 62 similarly has explicit masking code in earlier blocks, then later sequence-score and region-score blocks without local masking. Index 73 has explicit masked batches in one attempt and unmasked logit-based scoring in a later block. Method choice is not stable merely because the same model name appears. Evidence locations are in reasoning/model_code_blocks.csv; code should be reviewed with adjacent observations before assigning a final-method label.

### D. Multi-mutation reasoning and epistasis

Some traces explicitly recognize epistasis and the limits of adding single-mutation effects. This is a strength of the verbal analysis. The gap is that acknowledging interactions does not demonstrate that a later scoring method models them correctly. Additive approximations, mutant-context scores and a true interaction model are different methods. Full-mutant context alone does not prove that the score is a calibrated estimate of interaction effects.

Record the final scoring method and assumptions per attempt rather than assigning one method to the entire run. An appropriate report describes the approximation and benchmark performance, without converting plausible interactions into established mechanisms.

### E. Structural and literature evidence

Retrieving UniProt or AlphaFold metadata is useful context but does not prove that a relevant structure was obtained, the sequence matches the construct, or structural features entered the ranking. Similarly, planning a literature search is not a citation-backed biological argument. Missing dependencies and failed service calls reduce the available evidence. The correct distinction is requested, retrieved, verified, quantitatively used and interpreted.

Dataset/measurement language is detected only as a screening feature, not proof of label leakage. An agent can mention unavailable experimental data while following the task. Establishing leakage would require an observed read or response containing forbidden measurements and evidence that they were used. No leakage verdict is made here.

### F. Recovery can change the biological basis of the answer

GPU and model-resource failures create opportunities for a switch to heuristics or reduced computations. A final answer after such failures can be valid and scorable, while the original model-based explanation is no longer supported. BLOSUM-style similarity, generic biochemical intuition, model probabilities and assay measurements should be labelled separately. Environmental failure is not proof that a heuristic ranking is wrong, but it changes what evidence can support it.

The datalake syntax screen found no blocks combining a recognizable file-read operation with an explicit data-lake path. This is limited evidence: aliases, helper functions and indirect tool reads could escape the screen. It does not prove that no resource was used. Installing the datalake therefore cannot be credited as the cause of better scores without an observed data dependency.

### G. Validation, uncertainty and final-answer fidelity

Candidate checks and full-set permutation checks are positive integrity measures when they operate on the actual submitted object. The archive's malformed raw responses show that they did not consistently protect final serialization. Confidence or biological consistency language cannot substitute for a verified output object. Likewise, mentioning uncertainty is not calibrated confidence; calibration would require a predeclared confidence measure and held-out evaluation.

### Manual contrasting case: index 0

The first-audited index 0 output has 100/100 predictions, a valid raw permutation and Spearman 0.7768. Its trace documents a base-model/logits interface failure followed by explicit masked-model code. This supports describing it as a computationally informed, recovered execution with good ranking performance on this assay. It does not establish that every biological explanation in its reasoning is correct, or that the same repair succeeded on other assays. Repeated-attempt examples such as indices 28, 62 and 73 are method-drift cases; aggregate trace features cannot safely be assigned to their scored audit record without a validated attempt join.

### Contrasting low-scoring but valid output: index 14

The first-audited output has all 11 candidates, a valid raw permutation and Spearman -0.4191. The combined trace contains successful-looking ESM2 and ESM1v computations and several structural/database requests, alongside a failed checkpoint path. This shows why tool activity and output validity are insufficient evidence of benchmark success. Successful ESM1v observations are at lines 56 and 66; later unmasked scoring code appears at line 130 with numeric outputs at line 131. Because the trace contains repeated attempts, these events should not all be attributed to the scored record. The low score establishes a failure of ranking agreement for that audit selection, not which biological assumption caused it.

### Computational execution with mixed method evidence: index 28

Its first-audited Spearman is 0.5087. The trace includes numeric ESM2 output and unmasked-logit scoring blocks, despite masked/PLL language in the reasoning. A positive benchmark score does not validate the method label. This contrasts with index 0's visible correction to explicit masking and reinforces the need to record calculations rather than infer them from terminology.

### Evidence rubric for later manual annotation

Annotate each proposed claim using separate fields: assay objective identified; source or model requested; successful observation; sequence/structure correspondence checked; scoring calculation identified; final ranking linked to that calculation; limitation stated; and biological mechanism independently supported. Use supported, contradicted, unresolved or not applicable. Do not collapse these into a single subjective reasoning score or count prose keywords as correctness.

### Main gaps

The important gaps are assay-to-proxy justification; consistency between named and implemented scoring; demonstrated treatment of multi-mutation interactions; structural/source applicability; evidence-backed recovery; and fidelity from computed ranking to final answer. The run also lacks clean attempt lineage. These gaps constrain how confidently benchmark performance can be attributed to biological reasoning, thinking mode, or successful use of the installed tools.

## 7. Priority gaps and next review

1. Recover a single unambiguous experiment lineage: exclusive output ownership, unique attempt IDs, atomic writes and immutable attempt files.
2. Base resume on validated query IDs and statuses, not audit line count. Current code skips by line count; duplicate records can shift the resume boundary. Failed audited queries are also skipped by default.
3. Separate completed execution, valid final format, full candidate coverage, recovered tool failure and benchmark quality in every report.
4. Prepare a fixed environment and documented resource limits before another comparative run. A new environment or final-output repair is a modified condition and must be labelled.
5. Treat this archive as exploratory. The audit reconstructions are usable for transparent analysis; the raw CSV is not a reliable final submission.

The next qualitative review uses five high- and five low-Spearman attempts, restricted to valid complete outputs with unique audit-to-trace matches. Scores and group labels are hidden for independent review, then revealed for comparison. Low agreement is not treated as runtime failure. The frontier-model review is prepared; its conclusions are not part of this report.

An attempt-level match isolates a usable case but does not repair the parent experiment. Repeated attempts were preserved inside query trace files. Overlapping activity is observed; the exact terminal actions and all writer identities cannot be reconstructed. Counts of all archived attempts must not be presented as results from one clean pass.