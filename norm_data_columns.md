# final_benchmark_v7_clean norm_data columns

DMS_score is the canonical numerical assay score used for ranking evaluation.
It is retained in every target and context file. DMS_score_raw and construction,
processing, masking, and annotation columns are excluded from the release tables.
The pre-cleanup files are archived under
final_benchmark_v7_nondata_20260820/backup/20260831_pre_norm_extra_cleanup/.

## Core columns

| Column | Description |
|---|---|
| candidate_group_id | Candidate-group identifier associating rows with one task instance. Normalized to `{assay_id}_T{n}` (for example `COMBINGYM_CreiLOV_fluorescence_log_mean_T2`); one candidate group per assay per task. |
| mutant | Canonical mutation notation, such as A12V or A12V+G35L. |
| mutated_sequence | Protein sequence carrying the listed mutations. |
| DMS_score | Canonical assay score used for evaluation; larger values follow the assay-resolved better-performance direction. |

## T1 single-mutant generation

T1 retains the core columns plus candidate_label, which identifies the
single-mutant candidate-set label.

## T2 random multi-mutant ranking

T2 retains only the core columns. Mutation count and candidate role are
derivable from the mutation notation and the task directory/file contract.

## T3 anchor-successor ranking

T3 retains only the core columns. The anchor and successor constraints are
recorded in the task assay.csv metadata; they are constant across each
norm_data file and are not duplicated per row.

## T4 single-context combo ranking

T4 target files retain the core columns only. Component single-mutant measurements are provided through the corresponding single_mutant_context.csv file and are not duplicated in each target row.

T4 single_mutant_context.csv files retain the core columns only. Each row is a
measured single-mutant context record whose DMS_score and mutated_sequence are
exposed to the model.
