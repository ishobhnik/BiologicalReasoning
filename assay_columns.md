# final_benchmark_v7_clean assay metadata

All paths in these tables are POSIX paths relative to final_benchmark_v7_clean/.
The root assay.csv is an assay-level table with one row per unique assay_id and no task-specific fields.
Each task table contains the assay metadata plus the task-specific count/context fields listed below.
DMS_filename is relative to the task directory; task_data_path is relative to
the final_benchmark_v7_clean root. The two paths are retained for compatibility with
existing loaders and release-level navigation.

| Column | Description |
|---|---|
| assay_id | Stable identifier for the assay--task record. |
| task_name | Benchmark task interface containing the record. |
| source_dataset | Dataset or curation source. |
| uniprot_id | UniProt accession from source metadata, conflict-free historical metadata, a validated PDBe/UniProt database match, or an exact sequence-supported literature/database match; blank means no reliable accession was available. |
| DMS_filename | Filename or assay-level data identifier for normalized measurements. |
| task_data_path | Relative path to the task-specific normalized assay data. |
| primary_task_class | Primary benchmark class for stratification. |
| fitness_type | Broad biological objective. |
| readout_subclass | Fine-grained assay readout subclass; all records are populated. |
| assay_modality | Experimental measurement modality. |
| fitness_subtype | Specific phenotype/readout taxonomy. |
| wildtype_sequence | Wild-type protein sequence for the assay. |
| sequence_length | Length of the wild-type sequence. |
| single_site_mutation_coverage | Fraction of wild-type positions represented by measured single substitutions. This is empty only for the FLAb T2 library that has no single-mutant measurements from which to calculate coverage. |
| biophysical_directness | Categorical directness: low (former scores 1--2), medium (3), or high (4--5). |
| n_rows | Number of retained normalized measurement rows. |
| n_positions | Number of sequence positions represented among retained variants. |
| a3m_relative_path | Relative path to the assay-linked A3M alignment. |
| a3m_status_detail | Status and coverage detail for the linked A3M alignment. |
| n_random_candidates | T2 random candidate-pool size. |
| n_random_multi | T2 selected multi-mutant candidate count. |
| n_random_multi_2 | T2 selected double-mutant count. |
| n_random_multi_3plus | T2 selected candidates with at least three substitutions. |
| multi_3plus_fraction | T2 fraction with at least three substitutions. |
| n_multi_available | T2 available multi-mutants before sampling. |
| anchor_mutant | T3 measured anchor mutant. |
| anchor_DMS_score | T3 normalized score of the anchor mutant. |
| anchor_mutation_count | Number of substitutions in the T3 anchor. |
| anchor_effect_provided | Whether the anchor effect is provided as context. |
| anchor_is_multi_mutant | Whether the T3 anchor contains multiple substitutions. |
| n_successors_available | T3 measured successors available after the anchor. |
| n_successors_selected | T3 successors included in the candidate set. |
| n_context_single | T4 visible measured single-mutant context rows. |
| n_combo_candidates | T4 hidden multi-mutant candidate count. |
| n_combo_available | T4 available multi-mutants before selection. |
| single_context_data_path | T4 relative path to the visible single-mutant context table. |
