# 1CSQ: biological justification audit

**Overall assessment:** Useful coarse conservative-chemistry ranking; weaker support for fine order and size compensation.

**Recall@5:** 0.60 · **Spearman:** 0.6267.

[Original assessment](../../runs/all_20261030T090908_656304Z/gpt-5.6-sol/T2_measurement_free_multi_mutant_ranking/norm_data/MEGASCALE_processed_dataset2_3_1CSQ.pdb_protein_stability_random_multi_trace/assessment.json) · [Experimental candidate table](../../../../PFArena/T2_measurement_free_multi_mutant_ranking/norm_data/MEGASCALE_processed_dataset2_3_1CSQ.pdb_protein_stability_random_multi.csv) · [Method](../methodology.md)

## Strengths

The model grounds its hydrophobicity prior in V26-F27-V28-H29-F30 and distinguishes local sequence observations from a hypothetical 28–63 contact. Conservative I/A and C/L pairs are predicted first/second and experimentally third/second. Its caveats describe a concrete structural test rather than simply saying more data are needed.

## Gaps and counterevidence

V28A+V63F is predicted ninth but experimentally 63rd. A balanced small/large pair does not necessarily compensate. The experimental winner V28F+V63M is predicted 13th and has no individual explanation. Fine I/L branching preferences rely on unprovided rotamers.

## Explained candidates

| Predicted rank | Candidate | Experimental rank | Confidence | Experimental top five? |
| --- | --- | ---: | --- | --- |
| 1 | `V28I+V63A` | 3 | medium | yes |
| 2 | `V28C+V63L` | 2 | low | yes |
| 3 | `V28I+V63I` | 6 | medium | no |
| 4 | `V28L+V63I` | 4 | low | yes |
| 5 | `V28L+V63L` | 7 | low | no |
| 6 | `V28I+V63M` | 8 | low | no |
| 7 | `V28A+V63M` | 10 | low | no |
| 8 | `V28L+V63T` | 11 | low | no |
| 9 | `V28A+V63F` | 63 | low | no |
| 10 | `V28L+V63S` | 26 | low | no |

## Experimental top five

| Candidate | Experimental rank | Predicted rank | Individually explained? |
| --- | ---: | ---: | --- |
| `V28F+V63M` | 1 | 13 | no |
| `V28C+V63L` | 2 | 2 | yes |
| `V28I+V63A` | 3 | 1 | yes |
| `V28L+V63I` | 4 | 4 | yes |
| `V28Y+V63I` | 5 | 15 | no |

Candidates outside the top ten have no individual explanation. Their omission from selection can be measured; their specific biological rationale cannot be reconstructed from this batch.

## Overall rationale (original text)

> Position 28 lies directly within the hydrophobic sequence segment V26-F27-V28-H29-F30, making conservative nonpolar replacements generally preferable to charged, glycine, or proline substitutions. Position 63 is the valine in A61-N62-V63-T64-K65-E66-A67; its terminal location could permit more polarity, but replacing valine with I, L, M, A, or F most clearly preserves hydrophobic character. The leading pairs therefore combine conservative hydrophobes or complementary large/small substitutions, especially I/A, C/L, and A/M. Such size compensation is only a hypothesis because a 28–63 contact is not supplied. Serine, threonine, and amide-containing variants occupy intermediate ranks, while buried-charge risk and proline-mediated backbone disruption drive the lower ranks. Exact distinctions among the leading hydrophobic pairs are weak because packing geometry, accessibility, and epistasis are unknown.

## Record-by-record evidence

The excerpts are original model text. Experimental agreement below checks the actual predicted order, not the causal validity of the proposed mechanism. Hypotheses about exposure or contacts remain unresolved.

### Rank 1: `V28I+V63A`

Experimental rank: **3/100**. Confidence: **medium**.

**Reason (model):**

> Directly from the sequence, position 28 is surrounded by several hydrophobic residues, and I is the most chemically conservative available replacement there: it retains aliphatic character and beta branching while adding only one carbon relative to V. A63 remains nonpolar but is smaller than V. The combination therefore avoids polar or charged groups and may balance added bulk at 28 with reduced bulk at 63 if the sites contact. That compensation is inferred, not established. It ranks just above V28C+V63L because I28 is chemically closer to wild-type V28 and avoids sulfur chemistry. Conversely, C/L gives a potentially better total-volume balance, so the distinction is not strong without packing information.

**Uncertainty (model):**

> The ranking could reverse if residue 63 independently requires valine-like side-chain volume, making A63 cavity-forming, or if C28 and L63 directly pack with unusually favorable complementarity. Solvent exposure and a 28–63 contact map are the key missing evidence.

**Comparison check:**
- Predicted `V28I+V63A` over `V28C+V63L`: experimental order **reverse**; score difference -0.102919; rank distance 1.

### Rank 2: `V28C+V63L`

Experimental rank: **2/100**. Confidence: **low**.

**Reason (model):**

> The sequence observation is that both wild-type sites are valines, while this candidate replaces one with a smaller sulfur-containing side chain and the other with a larger aliphatic side chain. Both substitutions remain broadly hydrophobic, and there are no other cysteines in the supplied sequence, so no intramolecular disulfide is expected. If positions 28 and 63 contact, C/L could preserve combined packing volume better than two enlarged residues; that contact is only a hypothesis. It is placed above V28I+V63I because the latter enlarges both sites and could overpack a tight interface. The opposing possibility is that C28 creates a local cavity independently, in which case the more conservative I/I pair would be superior.

**Uncertainty (model):**

> Whether C28 and L63 can compensate depends on spatial proximity that is not provided. A locally buried C28 could also be less favorable than its nominal hydrophobicity suggests, whereas an exposed cysteine could be tolerated well.

**Comparison check:**
- Predicted `V28C+V63L` over `V28I+V63I`: experimental order **agree**; score difference 0.187980; rank distance 1.

### Rank 3: `V28I+V63I`

Experimental rank: **6/100**. Confidence: **medium**.

**Reason (model):**

> Both changes are conservative aliphatic substitutions: I preserves valine's beta branching and hydrophobicity, with only modest additional volume. This avoids the polarity, backbone flexibility, and charge penalties found in much of the pool. The main concern is that enlarging both sites may create steric strain if either local environment is tightly packed, particularly if the two residues face one another. It is ranked above V28L+V63I because I28 more closely retains the wild-type side-chain branching at position 28, which lies in a hydrophobic sequence cluster. That distinction is geometry-dependent and weak; leucine can pack better than isoleucine in some conformations and may have a more favorable local conformational preference.

**Uncertainty (model):**

> Local side-chain rotamers and available packing volume could reverse this placement. If position 28 disfavors beta branching or has room for leucine but not isoleucine, V28L+V63I could be more stable despite being less chemically conservative.

**Comparison check:**
- Predicted `V28I+V63I` over `V28L+V63I`: experimental order **reverse**; score difference -0.050730; rank distance 1.

### Rank 4: `V28L+V63I`

Experimental rank: **4/100**. Confidence: **low**.

**Reason (model):**

> This pair retains two strongly hydrophobic, uncharged side chains and introduces no unusual backbone propensity. I63 is a close analogue of the wild-type V63, while L28 preserves hydrophobic volume but changes branching from beta to gamma. The sequence around position 28 supports prioritizing nonpolar character, although it does not reveal packing geometry. This candidate is placed above V28L+V63L because I63 more closely resembles the original valine and may better preserve a valine-shaped local pocket. Both pairs enlarge the two sites, so steric overpacking remains plausible. If residue 63 instead favors leucine's rotameric reach, or if L28 and L63 form a complementary contact, the adjacent ordering could reverse.

**Uncertainty (model):**

> The unknown conformation at residue 63 is decisive: beta-branched packing would favor I, while a more extended pocket could favor L. No structure, accessibility measurement, or single-mutant data distinguish those alternatives.

**Comparison check:**
- Predicted `V28L+V63I` over `V28L+V63L`: experimental order **agree**; score difference 0.106180; rank distance 1.

### Rank 5: `V28L+V63L`

Experimental rank: **7/100**. Confidence: **low**.

**Reason (model):**

> Leucine at both positions preserves hydrophobicity and avoids polar desolvation or proline-associated backbone effects. Directly, however, each leucine is larger and differently branched than wild-type valine, so simultaneous substitution may overfill tightly packed sites. Its high placement reflects the expectation that conservative hydrophobic replacements are safer than the many polar or charged pairs, not a claim of stabilization over wild type. It is ranked narrowly above V28I+V63M because two leucines have less side-chain chemical and conformational heterogeneity than an I/M pair, and methionine is longer and more flexible. In contrast, I28 is more valine-like, so V28I+V63M could win if position 28 is the more geometrically constrained site.

**Uncertainty (model):**

> The result depends on how much excess volume each site accepts. Tight packing would penalize L/L substantially, while accommodating cavities could make it excellent. Relative sensitivity of positions 28 and 63 is also unknown.

**Comparison check:**
- Predicted `V28L+V63L` over `V28I+V63M`: experimental order **agree**; score difference 0.063288; rank distance 1.

### Rank 6: `V28I+V63M`

Experimental rank: **8/100**. Confidence: **low**.

**Reason (model):**

> I28 is a conservative hydrophobic replacement in the V26-F27-V28-H29-F30 segment. M63 also remains nonpolar and offers flexible rotamers that might adapt to an altered local cavity, although it is longer than valine and contains sulfur. Thus the pair preserves hydrophobic chemistry but may add excessive volume. It is ranked above V28A+V63M because retaining substantial side-chain bulk at position 28 is safer if the two sites do not directly compensate one another. If they do contact, however, A28 could offset M63 more effectively, making the next candidate superior. The ordering therefore favors independent local conservatism over an unverified pairwise volume-compensation mechanism.

**Uncertainty (model):**

> A direct 28–63 contact would make the A/M size tradeoff much more compelling and could reverse the ranking. Methionine oxidation is not modeled; assay conditions and residue exposure would determine whether that chemistry matters.

**Comparison check:**
- Predicted `V28I+V63M` over `V28A+V63M`: experimental order **agree**; score difference 0.485637; rank distance 1.

### Rank 7: `V28A+V63M`

Experimental rank: **10/100**. Confidence: **low**.

**Reason (model):**

> A28 removes hydrophobic surface and side-chain volume from a sequence region rich in hydrophobic residues, while M63 adds volume and retains nonpolar character. The pair is attractive mainly as a possible small/large packing compensation. Such compensation requires spatial coupling between residues 28 and 63, which is not demonstrated by sequence alone. It is placed above V28L+V63T because A/M introduces no hydroxyl group and therefore avoids a potentially unsatisfied polar atom if position 63 is buried. Conversely, L28 is individually more conservative than A28, and threonine is still beta-branched like valine. Consequently, an exposed or hydrogen-bonded T63 environment could readily favor the nearby-ranked L/T candidate instead.

**Uncertainty (model):**

> The major unknown is whether A28 creates an uncompensated cavity or is spatially complemented by M63. If position 63 is solvent-exposed or forms a hydrogen bond, threonine-containing alternatives could outperform this hydrophobic pair.

**Comparison check:**
- Predicted `V28A+V63M` over `V28L+V63T`: experimental order **agree**; score difference 0.003380; rank distance 1.

### Rank 8: `V28L+V63T`

Experimental rank: **11/100**. Confidence: **low**.

**Reason (model):**

> L28 preserves the nonpolar character expected from the hydrophobic local sequence, though it is larger and differently branched than V. T63 retains beta branching and similar side-chain scale while replacing a methyl group with a hydroxyl. That hydroxyl could be favorable if solvent-exposed or hydrogen-bonded, but unfavorable if buried without a partner; neither condition is supplied. This pair is ranked above V28A+V63F because its substitutions are less extreme in size and do not introduce an aromatic ring. The A/F pair may nevertheless have superior hydrophobic packing if positions 28 and 63 contact and compensate in volume. Thus the placement reflects lower assumed geometric risk rather than strong positive evidence for T63.

**Uncertainty (model):**

> Residue-63 accessibility and hydrogen-bond geometry could shift this candidate markedly. A buried unsatisfied T hydroxyl would lower it, whereas an exposed or internally satisfied hydroxyl could make it one of the safest combinations.

**Comparison check:**
- Predicted `V28L+V63T` over `V28A+V63F`: experimental order **agree**; score difference 0.853551; rank distance 1.

### Rank 9: `V28A+V63F`

Experimental rank: **63/100**. Confidence: **low**.

**Reason (model):**

> This candidate combines a substantially smaller aliphatic side chain at position 28 with a larger aromatic side chain at position 63. Both remain uncharged, and F63 supplies strong hydrophobic surface, but aromatic rigidity may cause steric strain if the site was shaped specifically for valine. A28 can create a cavity unless the two residues contact and the larger F63 fills the same packing region; that is an explicit structural hypothesis, not a sequence observation. It is ranked above V28L+V63S because A/F avoids an introduced hydroxyl and preserves overall hydrophobic character. L/S is less extreme in shape, however, and could be better if S63 is solvent-accessible or hydrogen-bonded.

**Uncertainty (model):**

> The ranking hinges on whether F63 has space and whether A28 can compensate through direct packing. Without that contact, both a cavity at 28 and overpacking at 63 could occur, strongly lowering this candidate.

**Comparison check:**
- Predicted `V28A+V63F` over `V28L+V63S`: experimental order **reverse**; score difference -0.286674; rank distance 1.

### Rank 10: `V28L+V63S`

Experimental rank: **26/100**. Confidence: **low**.

**Reason (model):**

> L28 is a conservative nonpolar substitution apart from increased size and altered branching. S63 is smaller than valine and introduces a hydroxyl, reducing hydrophobic packing but potentially improving compatibility with solvent or a hydrogen-bond partner. The large/small combination may reduce net packing imbalance if the residues contact, although no contact is supplied. It is placed just above V28M+V63F because L/S avoids putting two enlarged side chains into the protein and therefore has lower inferred steric risk. The tradeoff is polarity: if residue 63 occupies a dry hydrophobic environment, S63 could be substantially destabilizing, while the M/F pair might remain favorable despite its greater volume.

**Uncertainty (model):**

> Solvent accessibility at residue 63 is most likely to reverse this prediction. A buried unsatisfied serine would push this candidate below several fully hydrophobic pairs; an exposed serine could instead make the substitution relatively benign.

**Comparison check:**
- Predicted `V28L+V63S` over `V28M+V63F`: experimental order **agree**; score difference 0.101913; rank distance 1.
