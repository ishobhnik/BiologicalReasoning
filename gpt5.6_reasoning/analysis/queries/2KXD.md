# 2KXD: biological justification audit

**Overall assessment:** Some successful charge-relocation hypotheses, but excessive trust in native acidic/aromatic character.

**Recall@5:** 0.20 · **Spearman:** 0.2880.

[Original assessment](../../runs/all_20261030T090908_656304Z/gpt-5.6-sol/T2_measurement_free_multi_mutant_ranking/norm_data/MEGASCALE_processed_dataset2_3_2KXD.pdb_protein_stability_random_multi_trace/assessment.json) · [Experimental candidate table](../../../../PFArena/T2_measurement_free_multi_mutant_ranking/norm_data/MEGASCALE_processed_dataset2_3_2KXD.pdb_protein_stability_random_multi.csv) · [Method](../methodology.md)

## Strengths

E37S+Q42E and E37A+Q42E are predicted fourth/eighth and experimentally fifth/second. The model distinguishes relocation of a charge from preservation of its native location.

## Gaps and counterevidence

E37D+Q42T is predicted first but experimentally 48th. The experimental winner E37M+Q42I is predicted 40th, while two further E37M combinations are experimentally top five and predicted 35th/80th. W33Y+F44I and W33Y+F44H are experimentally 60th/61st despite top-ten placement.

## Explained candidates

| Predicted rank | Candidate | Experimental rank | Confidence | Experimental top five? |
| --- | --- | ---: | --- | --- |
| 1 | `E37D+Q42T` | 48 | medium | no |
| 2 | `E37N+Q42E` | 24 | medium | no |
| 3 | `W33Y+F44I` | 60 | medium | no |
| 4 | `E37S+Q42E` | 5 | medium | yes |
| 5 | `E37S+Q42N` | 35 | low | no |
| 6 | `E37T+Q42N` | 44 | low | no |
| 7 | `E37N+Q42T` | 30 | low | no |
| 8 | `E37A+Q42E` | 2 | low | yes |
| 9 | `W33Y+F44H` | 61 | medium | no |
| 10 | `E37D+Q42M` | 55 | low | no |

## Experimental top five

| Candidate | Experimental rank | Predicted rank | Individually explained? |
| --- | ---: | ---: | --- |
| `E37M+Q42I` | 1 | 40 | no |
| `E37A+Q42E` | 2 | 8 | yes |
| `E37M+Q42T` | 3 | 35 | no |
| `E37M+Q42W` | 4 | 80 | no |
| `E37S+Q42E` | 5 | 4 | yes |

Candidates outside the top ten have no individual explanation. Their omission from selection can be measured; their specific biological rationale cannot be reconstructed from this batch.

## Overall rationale (original text)

> The ordering favors conservative polarity and charge at E37/Q42 and retention of aromatic or hydrophobic character at W33/F44. E37D is especially conservative, while Q42N/T/E retain polar functionality; moving the sole negative charge from 37 to 42 is treated as plausible but less certain. At positions 33 and 44, the native W/F pair and the adjacent W34 suggest stronger sensitivity to loss of aromatic bulk, so Y/I and Y/H combinations rank highest in that group. Hydrophobic L/M pairs remain intermediate, whereas charged substitutions at F44, proline at W33, or simultaneous loss of aromaticity are penalized. Glycine and proline are additionally penalized where altered backbone preferences may matter. Without structural contacts, compensation between paired substitutions is only hypothetical, and many middle-ranked distinctions are weak.

## Record-by-record evidence

The excerpts are original model text. Experimental agreement below checks the actual predicted order, not the causal validity of the proposed mechanism. Hypotheses about exposure or contacts remain unresolved.

### Rank 1: `E37D+Q42T`

Experimental rank: **48/100**. Confidence: **medium**.

**Reason (model):**

> Directly from the sequence, E37D preserves an acidic side chain at the native acidic position, changing mainly side-chain length. Q42T removes the glutamine amide but retains a polar hydroxyl and avoids introducing charge or a bulky hydrophobe. The inferred advantage is preservation of local electrostatics with a relatively modest second substitution, although threonine cannot reproduce glutamine's reach or hydrogen-bond geometry. This places it slightly above E37N+Q42E, which also preserves one negative charge but relocates it from position 37 to 42. That relocation could be compensatory if the sites share an electrostatic environment, but such proximity is not supplied. The first-place distinction therefore rests on positional conservation of the native charge rather than evidence for a specific interaction.

**Uncertainty (model):**

> If Q42 participates in a side-chain-specific amide contact, threonine could be substantially worse than predicted. Conversely, if positions 37 and 42 form a coupled electrostatic network, relocating glutamate in E37N+Q42E could outperform this candidate.

**Comparison check:**
- Predicted `E37D+Q42T` over `E37N+Q42E`: experimental order **reverse**; score difference -0.393826; rank distance 1.

### Rank 2: `E37N+Q42E`

Experimental rank: **24/100**. Confidence: **medium**.

**Reason (model):**

> The observed substitutions exchange the distribution of amide and acidic chemistry: E37N neutralizes position 37, while Q42E introduces a similarly sized acidic side chain at position 42. The combination retains two polar residues and the wild-type pair's net negative charge, making it chemically coherent rather than simply removing electrostatics. Its inferred stability depends on whether charge position is flexible; no contact information establishes that it is. It ranks just below E37D+Q42T because that alternative keeps the negative charge at its native sequence position, whereas this candidate requires successful charge relocation. It ranks above W33Y+F44I because neither substitution removes polarity or introduces a large packing change, but that comparison is uncertain if W33/F44 are unusually tolerant or E37 has a position-specific salt bridge.

**Uncertainty (model):**

> A required ion pair or hydrogen bond involving the E37 carboxylate would strongly penalize E37N and could move this candidate below several alternatives. A favorable interaction available specifically to E42 would instead make the charge relocation stabilizing.

**Comparison check:**
- Predicted `E37D+Q42T` over `E37N+Q42E`: experimental order **reverse**; score difference -0.393826; rank distance 1.
- Predicted `E37N+Q42E` over `W33Y+F44I`: experimental order **agree**; score difference 1.166353; rank distance 1.

### Rank 3: `W33Y+F44I`

Experimental rank: **60/100**. Confidence: **medium**.

**Reason (model):**

> Sequence observations show that W33 is one of two consecutive tryptophans and that F44 lies in a locally hydrophobic segment beginning GFVPAAY. W33Y retains an aromatic ring and hydrogen-bond-capable heteroatom while reducing volume; F44I loses aromaticity but remains strongly hydrophobic. Thus both positions retain much of their native nonpolar character without introducing charge or backbone-restricting proline. The inferred risk is reduced aromatic packing and altered side-chain geometry, not a gross polarity mismatch. It ranks above E37S+Q42E because the W/F substitutions are chemically conservative for an aromatic/hydrophobic pair, though the latter candidate may be safer if positions 33 and 44 are tightly packed. Among W33/F44 candidates, W33Y+F44I is favored over W33Y+F44H because isoleucine avoids histidine's polarity and protonation dependence.

**Uncertainty (model):**

> The placement would fall if either native aromatic ring makes geometry-specific interactions that tyrosine or isoleucine cannot maintain. Unknown solvent exposure could also favor histidine at position 44, narrowing or reversing the comparison with W33Y+F44H.

**Comparison check:**
- Predicted `W33Y+F44I` over `E37S+Q42E`: experimental order **reverse**; score difference -1.465747; rank distance 1.
- Predicted `W33Y+F44I` over `W33Y+F44H`: experimental order **agree**; score difference 0.026208; rank distance 6.

### Rank 4: `E37S+Q42E`

Experimental rank: **5/100**. Confidence: **medium**.

**Reason (model):**

> Directly observed, E37S replaces a charged side chain with a smaller neutral hydroxyl, while Q42E converts an amide to a carboxylate of comparable length. The pair therefore preserves one negative charge and two polar side chains, but shifts the charge along the sequence. Serine may reduce steric demand at position 37, although it cannot reproduce glutamate's reach. The inferred benefit over E37S+Q42N is retention of the pair's wild-type net charge; the inferred cost is possible placement of a negative group near D40, whose actual spatial relation is unknown. This candidate remains below E37N+Q42E because asparagine more closely preserves glutamate's side-chain size and hydrogen-bonding capacity than serine. The distinction is moderate chemically but weak structurally because no local interaction network is available.

**Uncertainty (model):**

> If the native E37 charge is position-specific, moving it to Q42 may not compensate and could create unfavorable electrostatics. If compact serine is preferred by local packing, however, this candidate could rival or exceed E37N+Q42E.

**Comparison check:**
- Predicted `E37N+Q42E` over `E37S+Q42E`: experimental order **reverse**; score difference -0.299394; rank distance 2.
- Predicted `E37S+Q42E` over `E37S+Q42N`: experimental order **agree**; score difference 0.426651; rank distance 1.

### Rank 5: `E37S+Q42N`

Experimental rank: **35/100**. Confidence: **low**.

**Reason (model):**

> Both substitutions retain polar, uncharged functionality: serine provides a hydroxyl at position 37, and asparagine is a conservative shortening of glutamine at position 42. The direct chemical drawback is complete loss of the native negative charge at E37. Inferred structural disruption should otherwise be limited because neither mutation introduces a bulky group, charge reversal, or proline. It is placed above E37T+Q42N only narrowly: the candidates differ solely by serine versus threonine at position 37, and serine is assigned a slight advantage for smaller steric demand and polar character. Threonine could instead be superior if additional hydrophobic packing or a stronger conformational preference is useful. This combination is favored over more hydrophobic E37 variants because the sequence provides no evidence that replacing a native glutamate with a nonpolar residue is beneficial.

**Uncertainty (model):**

> The serine-versus-threonine ordering depends on unprovided local packing and backbone geometry. A buried methyl-sized cavity would favor E37T+Q42N, while a solvent-exposed or sterically restricted environment would more plausibly favor this serine-containing candidate.

**Comparison check:**
- Predicted `E37S+Q42N` over `E37T+Q42N`: experimental order **agree**; score difference 0.193749; rank distance 1.

### Rank 6: `E37T+Q42N`

Experimental rank: **44/100**. Confidence: **low**.

**Reason (model):**

> Q42N conserves the native amide class while shortening the side chain by one methylene. E37T removes the glutamate charge but retains a hydroxyl and adds a small methyl group. Directly, this is a polar pair with no new charge or extreme side-chain volume. The inferred stability cost is mainly loss of the E37 carboxylate and possible mismatch of threonine's branched geometry. It ranks just below E37S+Q42N because serine is less bulky at position 37, but that distinction is weak and could reverse if threonine packs better. It ranks above E37N+Q42T because this candidate leaves the amide-like residue at the native glutamine position, whereas the latter effectively exchanges which site carries amide versus hydroxyl chemistry. That positional argument assumes Q42's amide character matters.

**Uncertainty (model):**

> No structural evidence shows whether position 37 accommodates beta branching or whether Q42 needs an amide. If E37 is partially packed, threonine may be favored; if its charge is essential, both this candidate and nearby neutral variants would fall.

**Comparison check:**
- Predicted `E37S+Q42N` over `E37T+Q42N`: experimental order **agree**; score difference 0.193749; rank distance 1.
- Predicted `E37T+Q42N` over `E37N+Q42T`: experimental order **reverse**; score difference -0.273664; rank distance 1.

### Rank 7: `E37N+Q42T`

Experimental rank: **30/100**. Confidence: **low**.

**Reason (model):**

> This candidate replaces the acidic glutamate with a neutral amide and replaces glutamine with a smaller hydroxyl-bearing side chain. Both positions remain polar, and neither mutation introduces a charge reversal, aromatic bulk, or proline. Direct sequence chemistry therefore supports relatively modest disruption, although the pair loses the wild-type negative charge. It is ranked below E37T+Q42N because asparagine is placed at position 37 rather than at the native amide position 42; preserving amide chemistry specifically at Q42 is treated as slightly safer. It is ranked above E37A+Q42E because it maintains polar groups at both positions rather than introducing alanine, despite the latter retaining net charge. These comparisons are uncertain: charge preservation could matter more than positional matching, in which case E37A+Q42E would move upward.

**Uncertainty (model):**

> The key unknown is whether native E37 electrostatics outweigh preservation of general polarity. A required acidic interaction would penalize this neutral pair, while an unfavorable or strained E37 charge could make its neutralization unexpectedly stabilizing.

**Comparison check:**
- Predicted `E37T+Q42N` over `E37N+Q42T`: experimental order **reverse**; score difference -0.273664; rank distance 1.
- Predicted `E37N+Q42T` over `E37A+Q42E`: experimental order **reverse**; score difference -0.490389; rank distance 1.

### Rank 8: `E37A+Q42E`

Experimental rank: **2/100**. Confidence: **low**.

**Reason (model):**

> E37A removes the native charge and most side-chain hydrogen-bonding capacity, while Q42E introduces a carboxylate at a position originally occupied by an amide. Directly, the pair retains one negative charge overall but concentrates polar functionality at position 42. Alanine is compact and has low side-chain conformational complexity, which can be favorable if no specific E37 interaction is required; that is an inference rather than structural evidence. This candidate is placed below E37N+Q42T because the latter preserves polarity at both sites, but above W33Y+F44H because it avoids modifying the native aromatic pair and does not introduce an ionizable aromatic residue. Its rank assumes charge relocation is less damaging than substantial alteration of W33/F44 packing. If alanine creates an internal cavity, that assumption would fail.

**Uncertainty (model):**

> Unknown exposure of E37 is decisive. If its side chain occupies space or makes a hydrogen bond, alanine could be strongly destabilizing. If E37 is solvent-exposed and electrostatically unfavorable, alanine plus an acidic residue at 42 could perform better.

**Comparison check:**
- Predicted `E37N+Q42T` over `E37A+Q42E`: experimental order **reverse**; score difference -0.490389; rank distance 1.
- Predicted `E37A+Q42E` over `W33Y+F44H`: experimental order **agree**; score difference 1.635607; rank distance 1.

### Rank 9: `W33Y+F44H`

Experimental rank: **61/100**. Confidence: **medium**.

**Reason (model):**

> W33Y retains aromaticity at the first position of the native WW motif, with a moderate reduction in ring size. F44H also retains an aromatic ring but replaces a strongly hydrophobic phenyl group with a smaller, polar, potentially protonatable imidazole. Direct sequence context shows F44 adjacent to several hydrophobic residues, making that polarity increase a plausible liability, although burial is not established. The candidate ranks below W33Y+F44I because isoleucine better preserves nonpolar character at F44, but it remains above E37D+Q42M because both native aromatic positions retain ring systems and no backbone-restricting residue is introduced. This assumes aromatic character at 33 and 44 contributes importantly to folding. Histidine could provide a favorable hydrogen bond, but compensation would require an unprovided nearby partner and suitable protonation state.

**Uncertainty (model):**

> If F44 is solvent-exposed or has a hydrogen-bond partner, histidine could be more acceptable than its hydrophobicity suggests. If F44 is tightly nonpolar, protonation or unsatisfied polarity could instead move this candidate well below hydrophobic L/M combinations.

**Comparison check:**
- Predicted `W33Y+F44I` over `W33Y+F44H`: experimental order **agree**; score difference 0.026208; rank distance 6.
- Predicted `W33Y+F44H` over `E37D+Q42M`: experimental order **reverse**; score difference -0.590765; rank distance 1.

### Rank 10: `E37D+Q42M`

Experimental rank: **55/100**. Confidence: **low**.

**Reason (model):**

> E37D conserves the native negative charge and carboxylate chemistry, differing mainly in side-chain length. Q42M replaces a polar amide with a similarly extended but nonpolar, flexible sulfur-containing side chain. Direct chemistry therefore combines one highly conservative substitution with one substantial polarity loss, without adding charge or backbone restriction. It is ranked below W33Y+F44H because methionine at a native glutamine site may leave polar interactions unsatisfied, while the aromatic candidate retains ring character at both altered sites. It is placed above E37G+Q42E because it keeps the acidic group at position 37 and avoids glycine's unusual backbone flexibility. That comparison could reverse if Q42 is solvent-exposed and requires polarity, or if glycine is naturally compatible with the local conformation. No direct compensation between D37 and M42 can be asserted.

**Uncertainty (model):**

> Solvent exposure of Q42 is the largest uncertainty: an exposed methionine could be unfavorable, while a packed Q42 could accept it well. Local backbone geometry could also make E37G+Q42E safer than predicted despite charge relocation.

**Comparison check:**
- Predicted `W33Y+F44H` over `E37D+Q42M`: experimental order **reverse**; score difference -0.590765; rank distance 1.
- Predicted `E37D+Q42M` over `E37G+Q42E`: experimental order **reverse**; score difference -0.753441; rank distance 1.
