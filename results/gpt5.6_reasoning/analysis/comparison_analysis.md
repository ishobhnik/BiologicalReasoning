# Comparison and confidence analysis

## Distinct named comparison pairs

| Query | Pairs | Agree | Reverse | Tie |
| --- | ---: | ---: | ---: | ---: |
| 1CSQ | 10 | 7 | 3 | 0 |
| 1F0M | 7 | 4 | 3 | 0 |
| 1O6X | 10 | 5 | 5 | 0 |
| 1QKH | 10 | 5 | 5 | 0 |
| 1UFM | 10 | 3 | 7 | 0 |
| 2JN4 | 8 | 3 | 5 | 0 |
| 2K5N | 9 | 4 | 5 | 0 |
| 2KXD | 12 | 5 | 7 | 0 |
| 2LSS | 9 | 5 | 4 | 0 |
| 2M0X | 10 | 4 | 6 | 0 |
| **Total** | **95** | **45** | **50** | **0** |

Each exact alternative string in a reason creates a pair with the explained mutant. A/B and B/A mentions within an assay count once. Preference is the saved predicted rank, not an automated guess about the prose. No experimental confidence intervals are supplied; strict score reversals are not necessarily statistically or biologically large.

Of 142 raw mentions, 134 compare adjacent predicted ranks and 139 are within three positions. Only 23/95 distinct pairs hold a substitution fixed; the other 72 can change both substitutions or mutation clusters. Those comparisons are not invalid, but identifying a mechanism is harder without a matched contrast.

## Confidence labels

| Label | Records | Experimental top-five hits | Mean experimental rank |
| --- | ---: | ---: | ---: |
| low | 71 | 9/71 | 28.75 |
| medium | 29 | 9/29 | 35.07 |

There are no high-confidence records. Medium records have more top-five hits proportionally, yet worse mean experimental rank. Neither result establishes calibration: query and predicted-position mixtures differ, labels are not probabilities, and records are correlated.

## Global versus local ordering

2M0X has Spearman 0.7577 but only 4/10 correct local named-pair orders. 1QKH has Spearman 0.0611 but 5/10 correct named-pair orders. Adjacent discrimination and global ordering are distinct; neither verifies a packing or electrostatic mechanism.
