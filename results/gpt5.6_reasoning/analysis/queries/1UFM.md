# 1UFM: biological justification audit

**Overall assessment:** One excellent charge-relocation selection coexists with large failures of conservative/polar prioritization.

**Recall@5:** 0.20 · **Spearman:** 0.0298.

[Original assessment](../../runs/all_20261030T090908_656304Z/gpt-5.6-sol/T2_measurement_free_multi_mutant_ranking/norm_data/MEGASCALE_processed_dataset2_3_1UFM.pdb_protein_stability_random_multi_trace/assessment.json) · [Experimental candidate table](../../../../PFArena/T2_measurement_free_multi_mutant_ranking/norm_data/MEGASCALE_processed_dataset2_3_1UFM.pdb_protein_stability_random_multi.csv) · [Method](../methodology.md)

## Strengths

Q49D+E53Q is predicted third and experimentally first. The explanation distinguishes preserved net charge from unchanged site-specific electrostatics, and qualifies the possible i/i+4 helix interpretation. The E53G explanation correctly recognizes the sequence-level GG motif and its possible turn/helix alternatives.

## Gaps and counterevidence

E14Q+E53D is predicted first but experimentally 44th; E14D+Q49K and E14D+E53G are predicted fourth/fifth but experimentally 86th/89th. Several strong hydrophobic combinations are ranked 80th or worse, including E14L+R55Y, experimentally second and predicted 85th. No individual reasons are available for those misses.

## Explained candidates

| Predicted rank | Candidate | Experimental rank | Confidence | Experimental top five? |
| --- | --- | ---: | --- | --- |
| 1 | `E14Q+E53D` | 44 | medium | no |
| 2 | `Q49H+E53Q` | 14 | low | no |
| 3 | `Q49D+E53Q` | 1 | low | yes |
| 4 | `E14D+Q49K` | 86 | low | no |
| 5 | `E14D+E53G` | 89 | low | no |
| 6 | `E14N+R55K` | 58 | medium | no |
| 7 | `E14T+R55K` | 42 | low | no |
| 8 | `E53A+R55H` | 15 | low | no |
| 9 | `E53N+R55T` | 8 | low | no |
| 10 | `E14A+R55N` | 73 | low | no |

## Experimental top five

| Candidate | Experimental rank | Predicted rank | Individually explained? |
| --- | ---: | ---: | --- |
| `Q49D+E53Q` | 1 | 3 | yes |
| `E14L+R55Y` | 2 | 85 | no |
| `E53L+R55K` | 3 | 20 | no |
| `E53L+R55M` | 4 | 80 | no |
| `E14V+R55W` | 5 | 91 | no |

Candidates outside the top ten have no individual explanation. Their omission from selection can be measured; their specific biological rationale cannot be reconstructed from this batch.

## Overall rationale (original text)

> The ordering favors combinations that retain polarity, charge character, and plausible conformational compatibility at E14, Q49, E53, and R55. E14Q/E14D and E53D/E53Q are comparatively conservative; R55K preserves the wild-type basic character. Alanine, asparagine, serine, threonine, and histidine combinations follow when they avoid bulky hydrophobic patches. Q49 and E53 are four residues apart, so coupled effects are possible if this segment is helical, but that is only a sequence-based hypothesis. Glycine at E53 is treated moderately because it precedes G54 and may increase local flexibility; glycine or proline at E14/Q49 is penalized more strongly in their ordered, hydrophobic-rich sequence contexts. Double aromatic or broadly hydrophobic substitutions rank poorly because they could expose nonpolar surface or overpack a core. Distinctions among central ranks remain weak without structural or epistatic evidence.

## Record-by-record evidence

The excerpts are original model text. Experimental agreement below checks the actual predicted order, not the causal validity of the proposed mechanism. Hypotheses about exposure or contacts remain unresolved.

### Rank 1: `E14Q+E53D`

Experimental rank: **44/100**. Confidence: **medium**.

**Reason (model):**

> Directly from the sequence, both substitutions modify acidic glutamates without introducing a bulky hydrophobe, glycine, or proline. E14Q preserves side-chain length and hydrogen-bonding capacity while removing one formal negative charge; E53D retains a carboxylate with a shorter reach. This combination therefore makes relatively small steric and polarity changes. The inferred advantage is reduced risk of disrupting an ordered surface or creating an exposed hydrophobic patch, although loss of the E14 charge could still remove a salt bridge. It is placed above Q49H+E53Q because the latter introduces an ionizable aromatic ring at Q49 and neutralizes E53 completely. That distinction is chemically plausible but not decisive without knowing local electrostatics.

**Uncertainty (model):**

> A buried E14 salt bridge or geometrically specific E53 interaction could make either change strongly unfavorable. Conversely, if E14 is an unsatisfied buried charge, E14Q could be stabilizing; solvent accessibility and contact geometry would most affect this placement.

**Comparison check:**
- Predicted `E14Q+E53D` over `Q49H+E53Q`: experimental order **reverse**; score difference -0.571194; rank distance 1.

### Rank 2: `Q49H+E53Q`

Experimental rank: **14/100**. Confidence: **low**.

**Reason (model):**

> Direct observations are that Q49H retains a polar side chain but adds an aromatic imidazole with pH-dependent charge, while E53Q closely preserves glutamate's size and hydrogen-bond geometry but removes its carboxylate charge. Neither substitution strongly increases aliphatic hydrophobicity or backbone flexibility. Q49 and E53 are four positions apart; if this sequence forms a helix, they could project toward a similar face, but that structural interpretation is unverified. The pair may maintain a hydrogen-bonding surface while reducing local negative charge. It ranks just above Q49D+E53Q because histidine offers both donor and acceptor chemistry and is less obligatorily charged than aspartate, although Q49D could be better if a negative group is specifically required.

**Uncertainty (model):**

> The decisive unknown is Q49's environment and assay pH. Histidine protonation could create favorable electrostatics or destabilizing charge burial, while Q49D could outperform it if this site normally participates in a salt bridge or remains fully solvent-exposed.

**Comparison check:**
- Predicted `Q49H+E53Q` over `Q49D+E53Q`: experimental order **reverse**; score difference -1.146344; rank distance 1.

### Rank 3: `Q49D+E53Q`

Experimental rank: **1/100**. Confidence: **low**.

**Reason (model):**

> Directly, this pair effectively relocates an acidic side chain within the Q49-to-E53 segment: Q49 becomes shorter and negatively charged, whereas E53 becomes an uncharged amide of similar size. The total number of acidic groups across these two positions is preserved, limiting the net charge change compared with many candidates. If the segment is structured, however, moving the charge by four residues may alter helix capping, hydration, or partner specificity. This candidate is placed above E14D+Q49K because it avoids introducing a new long basic side chain and keeps both substitutions strongly polar. The ordering is weak: if Q49 and E14 are near one another in the fold, the lysine in E14D+Q49K could instead form a favorable ion pair.

**Uncertainty (model):**

> A position-specific requirement for the E53 carboxylate would reverse the expected advantage, as glutamine cannot reproduce ionic interactions. Structural evidence showing Q49 buried would also penalize Q49D more severely than the current sequence-only ranking assumes.

**Comparison check:**
- Predicted `Q49D+E53Q` over `E14D+Q49K`: experimental order **agree**; score difference 2.474603; rank distance 1.

### Rank 4: `E14D+Q49K`

Experimental rank: **86/100**. Confidence: **low**.

**Reason (model):**

> E14D is the most conservative available change at position 14: it retains negative charge and only shortens the side chain. Q49K replaces a neutral amide with a flexible basic group, preserving strong water compatibility but changing charge and side-chain geometry. Lysine is also generally compatible with ordered backbone conformations, so this pair avoids the backbone risks associated with glycine or proline. It is ranked above E14D+E53G because Q49K leaves a substantial side chain and does not create a consecutive-glycine motif. A favorable E14D–Q49K electrostatic interaction is possible only if the residues are spatially close; sequence separation alone does not establish such compensation, so that possibility is not used as firm evidence.

**Uncertainty (model):**

> If Q49 is buried without a countercharge, lysine could be much more destabilizing than E53G. Alternatively, an E14–Q49 contact could make the charge pair unusually favorable. A structure or double-mutant cycle would most likely change this rank.

**Comparison check:**
- Predicted `E14D+Q49K` over `E14D+E53G`: experimental order **agree**; score difference 0.104810; rank distance 1.

### Rank 5: `E14D+E53G`

Experimental rank: **89/100**. Confidence: **low**.

**Reason (model):**

> Directly, E14D conserves the acidic character of E14, while E53G removes the E53 side chain entirely. Because residue 54 is already glycine, this creates a consecutive GG sequence at positions 53–54, increasing local backbone freedom and potentially weakening a regular conformation. The opposing possibility is that E53 lies at a turn or structural boundary, where glycine could be tolerated or even relieve strain. The conservative E14D substitution keeps the combined perturbation moderate, supporting a high rank. It is placed above E14N+R55K because it preserves the E14 charge, but the comparison is uncertain: E14N+R55K avoids the GG motif and retains a basic residue at position 55.

**Uncertainty (model):**

> The unknown conformation around E53-G54 is critical. If this is a tight turn, E53G may be favorable; if E53 supports a helix or specific side-chain interaction, the consecutive glycines could make this candidate substantially less stable.

**Comparison check:**
- Predicted `E14D+E53G` over `E14N+R55K`: experimental order **reverse**; score difference -0.643802; rank distance 1.

### Rank 6: `E14N+R55K`

Experimental rank: **58/100**. Confidence: **medium**.

**Reason (model):**

> R55K is highly conservative in charge and general polarity, although lysine lacks arginine's planar guanidinium group and multidentate hydrogen bonding. E14N removes a negative charge but retains an amide capable of donating and accepting hydrogen bonds. Thus, the pair preserves polar character at both sites and introduces no bulky aromatic group or backbone-disrupting residue. The principal inferred cost is loss of any E14 ionic interaction and potentially less favorable local conformational propensity for asparagine. It ranks narrowly above E14T+R55K because asparagine more closely reproduces glutamate's side-chain reach and hydrogen-bonding pattern. Threonine may nevertheless be superior if a shorter side chain or reduced conformational entropy is favored at position 14.

**Uncertainty (model):**

> E14 burial and secondary structure are unknown. Asparagine could satisfy a buried hydrogen bond or instead leave an unsatisfied polar group and weaken a helix. Those alternatives could readily swap this candidate with E14T+R55K.

**Comparison check:**
- Predicted `E14N+R55K` over `E14T+R55K`: experimental order **reverse**; score difference -0.253045; rank distance 1.

### Rank 7: `E14T+R55K`

Experimental rank: **42/100**. Confidence: **low**.

**Reason (model):**

> The R55K component retains the wild-type positive charge and is among the least drastic R55 substitutions in this pool. E14T replaces a long acidic side chain with a shorter neutral hydroxyl and introduces beta branching. Directly, polarity remains, but both charge and geometry change at position 14. The pair is favored because it avoids large exposed hydrophobes and maintains one member of the original acidic/basic composition. It is placed above E53A+R55H mainly because lysine more reliably preserves a positive charge than histidine, whose protonation is conditional. That advantage could be offset if E14 requires a carboxylate or if alanine at E53 strongly improves local packing or conformational propensity.

**Uncertainty (model):**

> The rank depends on whether E14 tolerates beta branching and charge loss. A buried acidic interaction would strongly penalize threonine, whereas an exposed or strained E14 could favor its smaller side chain. Assay pH also affects the nearby alternative's histidine.

**Comparison check:**
- Predicted `E14T+R55K` over `E53A+R55H`: experimental order **reverse**; score difference -0.525366; rank distance 1.

### Rank 8: `E53A+R55H`

Experimental rank: **15/100**. Confidence: **low**.

**Reason (model):**

> E53A removes a negative charge and replaces it with a small, conformationally permissive methyl side chain. R55H replaces the always-basic arginine with a shorter imidazole that can remain neutral or become positively charged depending on environment. The sequence directly shows E53 and R55 separated only by G54, so both changes alter the same short local segment, although no specific contact can be asserted. Alanine may avoid steric strain, while histidine retains more polar and potentially basic character than hydrophobic R55 substitutions. This candidate ranks just above E53N+R55T because R55H can preserve positive electrostatics and alanine avoids an additional polar group. The reverse ordering is plausible if neutral, hydrogen-bonding side chains are preferred.

**Uncertainty (model):**

> Local pH, histidine protonation, and the conformation of E53-G54-R55 could reverse this prediction. If E53 participates in an essential ionic interaction, alanine would be costly; if the segment is tightly packed, its small size could instead be advantageous.

**Comparison check:**
- Predicted `E53A+R55H` over `E53N+R55T`: experimental order **reverse**; score difference -0.219035; rank distance 1.

### Rank 9: `E53N+R55T`

Experimental rank: **8/100**. Confidence: **low**.

**Reason (model):**

> Both substitutions retain hydrogen-bonding capability while eliminating the original negative and positive charges. E53N preserves an amide of moderate size but is shorter than glutamate; R55T replaces arginine with a compact hydroxyl-bearing, beta-branched residue. This produces a locally neutral and polar E53-N/G54/R55-T segment without introducing aromatic bulk or glycine/proline at a mutated site. The combination may be favorable if the wild-type charges are solvent-facing or incompletely paired, but unfavorable if they form an electrostatic network. It is placed slightly above E14A+R55N because E53N is chemically closer to its wild-type residue than E14A is to glutamate. The local coupling of positions 53 and 55 could nevertheless generate nonadditive effects in either direction.

**Uncertainty (model):**

> A direct E53–R55 interaction or shared contact partner would dominate the outcome. Charge neutralization might remove an unfavorable local arrangement or destroy a stabilizing network. No supplied evidence distinguishes these possibilities or establishes threonine's steric fit.

**Comparison check:**
- Predicted `E53N+R55T` over `E14A+R55N`: experimental order **agree**; score difference 1.230215; rank distance 1.

### Rank 10: `E14A+R55N`

Experimental rank: **73/100**. Confidence: **low**.

**Reason (model):**

> E14A removes the glutamate charge and hydrogen-bonding side chain but introduces a small residue with low steric demand. R55N similarly removes positive charge while retaining a compact polar amide. The complete pair therefore neutralizes two charged positions without creating a broad hydrophobic surface; alanine is less problematic than larger aliphatic or aromatic replacements if E14 is exposed. Conversely, it could create a cavity if E14 is packed or remove an important salt bridge. This candidate is favored over Q49M+E53N because it avoids methionine's larger nonpolar surface at Q49, while still retaining polarity through R55N. Q49M+E53N could rank higher if Q49 is buried and methionine improves core packing.

**Uncertainty (model):**

> The most important missing information is E14 solvent accessibility. Alanine could be benign on an exposed ordered surface or destabilizing through cavity formation and lost electrostatics in a core. Q49 burial would also favor the nearby methionine-containing alternative.

**Comparison check:**
- Predicted `E14A+R55N` over `Q49M+E53N`: experimental order **reverse**; score difference -0.933724; rank distance 1.
