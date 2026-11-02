# Biological reasoning audit

Run: `all_20261030T090908_656304Z` · GPT-5.6-Sol · high effort · 24,576-token cap.

## Main finding

The explanations show useful substitution chemistry, explicit assumptions and specific uncertainty. Their main gap is discriminating site-specific stability: conservative chemistry, net-charge preservation and nominal size compensation often supply plausible stories without enough evidence for exact rank. These are stated justifications, not observed internal reasoning.

## Coverage

- All 100 explanation records, ten overall rationales and uncertainty statements reviewed. All 200 substituted WT identities match the supplied sequences.
- All 100 reasons name an alternative: 142 mentions, 95 distinct within-query comparison pairs.
- Experimental order agrees for 45/95 pairs (47.4%) and reverses for 50/95 (52.6%); no equal-score ties.
- 134/142 mentions compare adjacent predicted ranks; only 23/95 distinct pairs hold a substitution fixed.
- Confidence: 71 low, 29 medium, zero high. These are not calibrated probabilities.
- Mean recall@5: 0.28; mean Spearman: 0.4047. These are prediction metrics, not explanation-quality scores.

## Per-query overview

| Query | Recall@5 | Spearman | Experimental top-5 hits within explained top ten | Correct / distinct named pairs |
| --- | ---: | ---: | ---: | ---: |
| [1CSQ](queries/1CSQ.md) | 0.60 | 0.6267 | 3/5 | 7/10 |
| [1F0M](queries/1F0M.md) | 0.40 | 0.5473 | 2/5 | 4/7 |
| [1O6X](queries/1O6X.md) | 0.40 | 0.6867 | 3/5 | 5/10 |
| [1QKH](queries/1QKH.md) | 0.00 | 0.0611 | 0/5 | 5/10 |
| [1UFM](queries/1UFM.md) | 0.20 | 0.0298 | 1/5 | 3/10 |
| [2JN4](queries/2JN4.md) | 0.00 | 0.3430 | 0/5 | 3/8 |
| [2K5N](queries/2K5N.md) | 0.40 | 0.2124 | 3/5 | 4/9 |
| [2KXD](queries/2KXD.md) | 0.20 | 0.2880 | 2/5 | 5/12 |
| [2LSS](queries/2LSS.md) | 0.20 | 0.4939 | 1/5 | 5/9 |
| [2M0X](queries/2M0X.md) | 0.40 | 0.7577 | 3/5 | 4/10 |

The pair outcomes are descriptive: pairs are selected by the model, mostly neighboring in predicted rank, correlated and not representative of all candidate pairs. The 47.4% figure is not a statistical chance test or general biological-reasoning accuracy. A correct order does not verify its mechanism.

## Read next

- [Method and rubric](methodology.md)
- [Strengths](strengths.md)
- [Gaps](gaps.md)
- [Comparison and confidence analysis](comparison_analysis.md)
- [All comparison pairs](comparison_pairs.md)
- [Recommendations](recommendations.md)
- [Evidence sources](references.md)

Each query page includes a qualitative assessment, the original rationale, all ten original reasons and uncertainties, experimental ranks, and experimental top-five misses. [audit_data.json](audit_data.json) preserves the joined evidence; [review_notes.json](review_notes.json) preserves qualitative reviewer findings. Original run files are untouched. No new model calls were made.
