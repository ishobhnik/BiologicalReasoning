# 2LSS: biological justification audit

**Overall assessment:** A valid reciprocal-charge hit does not validate the neighboring helix/charge-preservation ordering.

**Recall@5:** 0.20 · **Spearman:** 0.4939.

[Original assessment](../../runs/all_20261030T090908_656304Z/gpt-5.6-sol/T2_measurement_free_multi_mutant_ranking/norm_data/MEGASCALE_processed_dataset2_3_2LSS.pdb_protein_stability_random_multi_trace/assessment.json) · [Experimental candidate table](../../../../PFArena/T2_measurement_free_multi_mutant_ranking/norm_data/MEGASCALE_processed_dataset2_3_2LSS.pdb_protein_stability_random_multi.csv) · [Method](../methodology.md)

## Strengths

D53N+N65D is predicted fifth and experimentally second. The text distinguishes reciprocal amide/carboxylate composition from proven compensation, and labels the possible E65-K69 i/i+4 interaction as conditional.

## Gaps and counterevidence

D53E+N65A and D53E+N65D are predicted first/second but experimentally 51st/74th. The winner D53N+N65H is predicted 14th, without an individual explanation. Ala/helix propensity and acidic preservation are used without an assigned backbone structure. Avoiding acidic groups near basic residues requires clearer geometry-specific justification, since favorable and unfavorable arrangements are both possible.

## Explained candidates

| Predicted rank | Candidate | Experimental rank | Confidence | Experimental top five? |
| --- | --- | ---: | --- | --- |
| 1 | `D53E+N65A` | 51 | medium | no |
| 2 | `D53E+N65D` | 74 | medium | no |
| 3 | `D53Q+N65A` | 15 | low | no |
| 4 | `D53Q+N65E` | 21 | low | no |
| 5 | `D53N+N65D` | 2 | low | yes |
| 6 | `D53E+N65C` | 27 | low | no |
| 7 | `D53T+N65A` | 10 | low | no |
| 8 | `D53S+N65S` | 20 | low | no |
| 9 | `D53S+N65E` | 11 | low | no |
| 10 | `D53A+N65E` | 55 | low | no |

## Experimental top five

| Candidate | Experimental rank | Predicted rank | Individually explained? |
| --- | ---: | ---: | --- |
| `D53N+N65H` | 1 | 14 | no |
| `D53N+N65D` | 2 | 5 | yes |
| `D53T+N65D` | 3 | 15 | no |
| `D53N+N65F` | 4 | 25 | no |
| `D53N+N65L` | 5 | 17 | no |

Candidates outside the top ten have no individual explanation. Their omission from selection can be measured; their specific biological rationale cannot be reconstructed from this batch.

## Overall rationale (original text)

> D53 occurs in the acidic sequence DLEEK, so retaining an acidic or at least polar side chain was favored over hydrophobic, aromatic, basic, glycine, or proline substitutions. N65 lies in AYAVNLRIK; small polar residues and alanine were prioritized, while excess positive charge near R67/K69, glycine, bulky aromatics, and especially proline were penalized. The C-terminal sequence is compatible with an ordered, potentially helical segment, but this is a hypothesis rather than a structural assignment; it motivates favoring alanine and disfavoring glycine/proline. Charge-swapping pairs such as Q53/E65 and N53/D65 retain one acidic side chain and rank relatively well. Rankings among Cys, His, neutral hydrophobics, and charge swaps are weak because burial and contacts are unknown. Proline-containing and doubly bulky or polybasic combinations occupy the bottom.

## Record-by-record evidence

The excerpts are original model text. Experimental agreement below checks the actual predicted order, not the causal validity of the proposed mechanism. Hypotheses about exposure or contacts remain unresolved.

### Rank 1: `D53E+N65A`

Experimental rank: **51/100**. Confidence: **medium**.

**Reason (model):**

> Sequence observation: D53 precedes LEE, and D-to-E preserves its negative charge and closely related carboxylate chemistry. N65 sits between V64 and L66 in a C-terminal segment containing several helix-compatible residues; replacing Asn with Ala removes an amide and introduces a small, conformationally simple side chain. The inferred benefit is preservation of the local acidic character at 53 while avoiding a bulky or additional charged group at 65. Ala could favor regular secondary structure, although it would eliminate any Asn-specific hydrogen bond. Relative to D53E+N65D, this candidate avoids adding a second carboxylate at position 65 and is therefore ranked first. That distinction is modest because Asp65 could instead be well solvated or interact favorably with nearby basic residues.

**Uncertainty (model):**

> The placement would reverse if N65 forms an essential side-chain hydrogen bond or if an acidic residue at 65 makes a favorable interaction with R67 or K69. Solvent exposure and local backbone conformation are the key missing information.

**Comparison check:**
- Predicted `D53E+N65A` over `D53E+N65D`: experimental order **agree**; score difference 0.214402; rank distance 1.

### Rank 2: `D53E+N65D`

Experimental rank: **74/100**. Confidence: **medium**.

**Reason (model):**

> Sequence observation: E53 is the most conservative available replacement for the wild-type Asp, maintaining a carboxylate in the DLEEK region. N65D retains a polar hydrogen-bond acceptor and similar side-chain scale but introduces a formal negative charge. This pair therefore changes chemistry less radically than most candidates and should usually preserve solubility better than hydrophobic or aromatic pairs. It ranks just below D53E+N65A because Asp has less favorable regular-helix propensity than Ala and may introduce an unnecessary charge within AYAVNLRIK. An opposing possibility is that D65 forms a favorable electrostatic interaction with R67 or K69, in which case this candidate could outperform the leader. Such compensation requires geometry not provided by the sequence.

**Uncertainty (model):**

> Unknown orientation of residues 65, 67, and 69 dominates the comparison. A salt bridge or solvent-exposed acidic face could favor Asp65, whereas burial or local charge frustration would make it substantially worse than Ala65.

**Comparison check:**
- Predicted `D53E+N65A` over `D53E+N65D`: experimental order **agree**; score difference 0.214402; rank distance 1.

### Rank 3: `D53Q+N65A`

Experimental rank: **15/100**. Confidence: **low**.

**Reason (model):**

> Sequence observation: Gln53 retains a polar amide and approximate side-chain reach but neutralizes the wild-type acidic group; Ala65 removes the Asn amide and is small. Thus neither substitution introduces steric bulk or a new charge cluster. The combination is favored because Ala can support a regular C-terminal conformation while Gln can still participate in hydrogen bonding near the native acidic segment. It remains below the two E53 variants because the negative charge at position 53 may contribute to solvation or electrostatics. Compared with D53Q+N65E, this candidate keeps position 65 uncharged and avoids relocating the carboxylate. That is beneficial if site 65 is partially buried, but unfavorable if an acidic side chain there can interact with nearby Lys or Arg.

**Uncertainty (model):**

> The rank depends on whether D53 requires charge rather than merely polarity and whether N65 is exposed. A required D53 salt bridge would demote this mutant, while a buried or helix-favoring Ala65 environment could strengthen its placement.

**Comparison check:**
- Predicted `D53Q+N65A` over `D53Q+N65E`: experimental order **agree**; score difference 0.040367; rank distance 1.

### Rank 4: `D53Q+N65E`

Experimental rank: **21/100**. Confidence: **low**.

**Reason (model):**

> Sequence observation: this pair replaces the acidic D53 with neutral Gln and the neutral N65 with acidic Glu, approximately preserving the pair's total charge while moving its location. Both substitutions retain hydrogen-bonding capability, and Gln/Glu are less conformationally disruptive than glycine or proline. If the C-terminal region adopts a regular helix, Glu65 is compatible with that backbone and could hypothetically interact with K69 at an i-to-i+4 spacing; no contact can be asserted without structure. Compared with D53N+N65D, the longer Q/E side chains generally have stronger helix propensity, motivating the higher rank. Conversely, the charge relocation could be harmful if D53 has a site-specific electrostatic role or if E65 is insufficiently solvent exposed.

**Uncertainty (model):**

> A structure could show that the acidic group is required specifically at 53, invalidating the charge-swap argument. It could also reveal either a favorable E65-K69 geometry or charge burial, producing opposite effects on stability.

**Comparison check:**
- Predicted `D53Q+N65E` over `D53N+N65D`: experimental order **reverse**; score difference -0.690111; rank distance 1.

### Rank 5: `D53N+N65D`

Experimental rank: **2/100**. Confidence: **low**.

**Reason (model):**

> Sequence observation: this is a reciprocal amide/carboxylate exchange. Asn53 closely resembles Asp53 in size but lacks charge, while Asp65 resembles Asn65 in size but gains charge; the pair therefore preserves one amide and one carboxylate overall. This compositional conservation makes the combination less disruptive than pairs introducing hydrophobic or bulky groups. It ranks below D53Q+N65E because Asn and Asp can be less favorable than Gln and Glu in an extended regular helix, an inference based only on sequence propensity. The shorter side chains could instead better reproduce native local geometry, so the order is uncertain. Any compensation from moving the acidic group requires suitable exposure or contacts at both sites, which are not supplied.

**Uncertainty (model):**

> Site-specific electrostatics could make the reciprocal exchange either nearly neutral or strongly destabilizing. Backbone conformation is also decisive: shorter N/D side chains may be preferable in a turn but less favorable in a helical segment.

**Comparison check:**
- Predicted `D53Q+N65E` over `D53N+N65D`: experimental order **reverse**; score difference -0.690111; rank distance 1.

### Rank 6: `D53E+N65C`

Experimental rank: **27/100**. Confidence: **low**.

**Reason (model):**

> Sequence observation: E53 conserves the native acidic chemistry, whereas C65 replaces the Asn amide with a smaller, weakly polar thiol. The wild-type sequence contains no other cysteine, so an intended intramolecular disulfide is not apparent from sequence alone. Preserving D53 gives this candidate an advantage over many neutral or hydrophobic substitutions at that site, and Cys65 is less bulky than aromatic or branched hydrophobic alternatives. It ranks below D53N+N65D because N-to-C is a more substantial loss of hydrogen-bonding character. It is placed above D53T+N65A because the latter removes the D53 charge entirely. That tradeoff is uncertain: Ala65 may support local structure better than Cys65, and an unpaired thiol can introduce assay-dependent oxidation effects.

**Uncertainty (model):**

> The largest uncertainty is the environment of residue 65. A buried, tightly packed site might tolerate Cys well, while an Asn-specific hydrogen bond or thiol oxidation during the assay could make this candidate appreciably worse.

**Comparison check:**
- Predicted `D53N+N65D` over `D53E+N65C`: experimental order **agree**; score difference 0.746852; rank distance 1.
- Predicted `D53E+N65C` over `D53T+N65A`: experimental order **reverse**; score difference -0.130803; rank distance 1.

### Rank 7: `D53T+N65A`

Experimental rank: **10/100**. Confidence: **low**.

**Reason (model):**

> Sequence observation: Thr53 removes the negative charge but retains a hydroxyl capable of hydrogen bonding; Ala65 is small and uncharged. Neither change creates a bulky side chain, a charge cluster, or a strong backbone disruptor. The pair is therefore expected to be comparatively tolerable if D53 mainly requires polarity rather than a carboxylate. Ala65 may favor a regular C-terminal conformation, while beta-branched Thr53 could be less accommodating in some backbone geometries. Relative to D53E+N65C, this candidate gains the potentially favorable Ala65 but loses the clearly conservative acidic substitution at 53, so it ranks slightly lower. Compared with D53S+N65S, it has a less conservative position-65 change but potentially stronger conformational stabilization from Ala.

**Uncertainty (model):**

> If D53 participates in an electrostatic interaction, Thr53 would be substantially worse than ranked. Conversely, if N65 is in a helix and lacks a specific hydrogen bond, Ala65 could make this pair outperform several charge-preserving candidates.

**Comparison check:**
- Predicted `D53E+N65C` over `D53T+N65A`: experimental order **reverse**; score difference -0.130803; rank distance 1.
- Predicted `D53T+N65A` over `D53S+N65S`: experimental order **agree**; score difference 0.070130; rank distance 1.

### Rank 8: `D53S+N65S`

Experimental rank: **20/100**. Confidence: **low**.

**Reason (model):**

> Sequence observation: both substitutions retain polar hydroxyl-containing side chains without introducing formal charge or large steric volume. Ser65 is chemically closer to Asn than Ala is because it can remain a hydrogen-bond donor and acceptor, although its side chain is shorter. Ser53 cannot reproduce the native carboxylate but can retain local hydration and some hydrogen-bonding capacity. This conservative size profile supports a high placement despite loss of the D53 negative charge. It ranks above D53S+N65E because Ser65 avoids introducing a new carboxylate near the C-terminal R67 and K69. However, Glu65 has stronger helix propensity and could make a favorable ionic interaction, so the distinction is weak and depends on local geometry.

**Uncertainty (model):**

> The ranking could reverse if position 65 benefits from a negative charge or if Ser65 cannot satisfy a native Asn hydrogen bond. The unknown importance of D53 charge also limits confidence in this otherwise chemically mild pair.

**Comparison check:**
- Predicted `D53S+N65S` over `D53S+N65E`: experimental order **reverse**; score difference -0.066432; rank distance 1.

### Rank 9: `D53S+N65E`

Experimental rank: **11/100**. Confidence: **low**.

**Reason (model):**

> Sequence observation: Ser53 removes the Asp charge but retains a small polar group, while Glu65 converts the Asn amide into a longer acidic side chain. The pair preserves one acidic residue overall, although at a different position, and avoids hydrophobic exposure or backbone-disrupting substitutions. Glu65 is compatible with regular secondary structure and might interact with K69 if the sequence adopts an appropriate helix, but that is only a hypothesis. Compared with D53A+N65E, the shared E65 leaves the decision at position 53: Ser retains hydrogen-bonding and polarity that Ala lacks, supporting the higher rank. It remains below D53S+N65S because relocating charge to 65 may create unfavorable local electrostatics or lose an Asn-like interaction.

**Uncertainty (model):**

> A favorable E65 interaction with nearby basic residues could raise this mutant above the Ser/Ser pair. Alternatively, site-specific requirement for a D53 carboxylate would make both charge-relocating substitutions more destabilizing than estimated.

**Comparison check:**
- Predicted `D53S+N65S` over `D53S+N65E`: experimental order **reverse**; score difference -0.066432; rank distance 1.
- Predicted `D53S+N65E` over `D53A+N65E`: experimental order **agree**; score difference 0.250248; rank distance 1.

### Rank 10: `D53A+N65E`

Experimental rank: **55/100**. Confidence: **low**.

**Reason (model):**

> Sequence observation: Ala53 deletes the native carboxylate and its hydrogen-bonding functionality, whereas Glu65 introduces an acidic, helix-compatible side chain in place of Asn. The pair maintains one net negative side chain across the two positions and contains no bulky or backbone-breaking residue. Ala53 may reduce local side-chain conformational entropy, but this cannot compensate for a required electrostatic interaction without favorable structural context. The candidate ranks below D53S+N65E because Ser53 preserves polarity with the same E65 substitution. It ranks above D53E+N65R because Arg65 would add positive charge near R67 and K69, potentially creating a polybasic region; nevertheless, retaining E53 could outweigh that concern, making this boundary especially uncertain.

**Uncertainty (model):**

> The outcome hinges on whether charge location matters more than net charge. An essential D53 interaction would demote this pair, whereas a favorable E65-K69 interaction and a structurally permissive Ala53 site could make it comparatively stable.

**Comparison check:**
- Predicted `D53S+N65E` over `D53A+N65E`: experimental order **agree**; score difference 0.250248; rank distance 1.
- Predicted `D53A+N65E` over `D53E+N65R`: experimental order **reverse**; score difference -0.276562; rank distance 1.
