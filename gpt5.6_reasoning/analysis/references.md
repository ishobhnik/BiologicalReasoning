# Evidence sources

## Local evidence

- [Saved batch](../runs/all_20261030T090908_656304Z/): exact requests, raw responses, parsed assessments and diagnostics.
- [Per-query evaluation](../runs/all_20261030T090908_656304Z/evaluation/per_query_metrics.csv).
- [Candidate data](../../../PFArena/T2_measurement_free_multi_mutant_ranking/).
- [Joined audit evidence](audit_data.json): all records, scores, sequences, comparisons and confidence counts.
- [Reviewer interpretations](review_notes.json).

Each query page links to its original assessment and candidate table. Quotes are from the user's saved model outputs. Experimental ranks refer only to the supplied 100-candidate pool. Original run files were not altered.

## Primary biological references

1. [Tsuboyama et al., Nature (2023), Mega-scale experimental analysis of protein folding stability in biology and design](https://pubmed.ncbi.nlm.nih.gov/37468638/), DOI 10.1038/s41586-023-06328-6. The primary abstract describes measured folding stability, selected double mutants, local-environment effects and thermodynamic couplings. It supports the assay context and the need for site-specific evidence, not a particular explanation generated here. The audit retains local PFArena score conventions rather than importing a raw energy sign convention.
2. [Cho et al., PNAS (2014), Energetically significant networks of coupled interactions within an unfolded protein](https://pubmed.ncbi.nlm.nih.gov/25099351/), DOI 10.1073/pnas.1402054111. Its indexed primary abstract reports coupling involving residues separated in the native structure and unfolded-state contributions. This supports the caution that energetic coupling is not synonymous with direct contact. It does not establish the same mechanism in these ten assays. Full-text endpoints were intermittently unavailable; no individual assay structure was inferred from this reference.

No coordinate files, modeled contacts, structural alignments, or pKa values were retrieved or assigned for the ten constructs. Mechanism-level conclusions remain limited accordingly.
