# Method, rubric and limitations

## Scope

Reviewed the saved ten-query batch `all_20261030T090908_656304Z`: 100 top-ten reasons, their uncertainty statements, and ten overall rationales. Joined experimental measurements after inference. No model requests were made. No structures were downloaded or assigned, and no single-mutant contributions, pKa values, contact maps or double-mutant cycles were established.

## Rubric

| Dimension | Review question |
| --- | --- |
| Mutation chemistry | Are changes in charge, polarity, aromaticity, size, flexibility and backbone constraints described meaningfully? |
| Sequence context | Does the argument use the supplied sequence, while distinguishing sequence neighborhoods from burial or contact? |
| Structural hypotheses | Are packing, cavities, secondary structure and hydrogen bonds established facts or explicitly unresolved hypotheses? |
| Multi-mutation effects | Does a compensation claim have evidence beyond opposing sizes or conserved total charge? |
| Comparisons | Does the named alternative differ in a way that supports the proposed relative placement? Does experiment support that placement? |
| Confidence and uncertainty | Are reversal conditions specific? Is chemical certainty being confused with rank certainty? |

Qualitative conclusions are reviewer interpretations, not numerical rubric scores. No synthetic biological-reasoning score is assigned. All 200 WT identities in the explained double-mutants were checked against the supplied sequences. That check does not validate every contextual or structural clause in the prose. A simple exact-name above/below scan raised no direction flags, but it is not a comprehensive logical-consistency proof.

## Experimental comparison procedure

1. Read the exact reason and uncertainty for each explained mutant.
2. Extract exact alternative candidate strings mentioned in the reason, excluding the explained mutant itself. References appearing only in uncertainty are not counted.
3. For each pair, take the preferred member from the actual saved ranking. This prevents ambiguous prose from defining a different order.
4. Compare the two experimental DMS scores, using PFArena's higher-is-better direction. Report agreement, reversal or a tie within 1e-12.
5. Deduplicate unordered pairs within each query, including reciprocal mentions. There are 142 mentions and 95 distinct pairs.
6. Report each candidate's experimental rank as one plus the number of pool candidates with a strictly greater score. This is a tie-inclusive lower rank bound within the supplied 100-candidate pool, not the full original assay library.

Numbers in this audit are normalized benchmark scores or ranks, not physical energies. Score differences do not establish effects relative to WT, single-mutant contributions, or an epistatic mechanism. Experimental confidence intervals are not provided in these candidate tables; small differences are not automatically significant.

## Interpretation limits

- Only top-ten predictions have individual explanations. For missed candidates outside that set, we can measure the miss but cannot infer the model's individual justification.
- Correct ordering does not establish a correct mechanism. Wrong ordering does not disprove a general chemical principle.
- Pairs are model-selected, predominantly adjacent in predicted rank, correlated, and not representative of all 4,950 possible pairs per query. The 47.4% agreement is not a chance test, independent-sample accuracy estimate, or significance result.
- Confidence labels are not probabilities. Query identity and predicted position confound the descriptive confidence comparisons.
- Requested caveats and named comparisons reflect prompt compliance; their presence does not establish causal faithfulness or spontaneous metacognition.
- A sequence-only hypothesis is not wrong merely because it lacks a structure. Its validity is unresolved until additional evidence is available.
- Contact is relevant to a literal shared-packing-volume mechanism, but energetic coupling can also be indirect or involve the unfolded state. Do not turn the contact caveat into a universal requirement for epistasis. See [references](references.md).

## Evidence files

`audit_data.json` contains all joined records, scores, pair outcomes, sequences, and counts. `review_notes.json` contains query-level qualitative interpretations. Each query Markdown file reproduces all ten original reasons and uncertainties and links to its original model output and candidate table. Original inference outputs have not been modified.
