# 1QKH: biological justification audit

**Overall assessment:** Chemically plausible caution is not enough to identify the experimentally important substitutions in this assay.

**Recall@5:** 0.00 · **Spearman:** 0.0611.

[Original assessment](../../runs/all_20261030T090908_656304Z/gpt-5.6-sol/T2_measurement_free_multi_mutant_ranking/norm_data/MEGASCALE_processed_dataset2_3_1QKH.pdb_protein_stability_random_multi_trace/assessment.json) · [Experimental candidate table](../../../../PFArena/T2_measurement_free_multi_mutant_ranking/norm_data/MEGASCALE_processed_dataset2_3_1QKH.pdb_protein_stability_random_multi.csv) · [Method](../methodology.md)

## Strengths

The S27T+S30G explanation allows glycine to help a strained turn instead of calling it universally harmful. Proposed E27 or D30 interactions with nearby arginines are explicitly conditional.

## Gaps and counterevidence

Neither the predicted top five nor top ten contains an experimental top-five candidate. D4E+S30A and D4N+S30A are experimentally 39th/59th. The experimental winner D4P+S27C is predicted 85th and has no individual explanation. Relief of the D4/D5 neighborhood is called a nonadditive local effect, but that alone does not establish coupling between D4N and S30A.

## Explained candidates

| Predicted rank | Candidate | Experimental rank | Confidence | Experimental top five? |
| --- | --- | ---: | --- | --- |
| 1 | `D4E+S30A` | 39 | medium | no |
| 2 | `D4N+S30A` | 59 | medium | no |
| 3 | `S27T+S30G` | 36 | low | no |
| 4 | `S27E+S30A` | 17 | low | no |
| 5 | `D4N+S30G` | 53 | low | no |
| 6 | `D4Q+S30Q` | 81 | low | no |
| 7 | `S27V+S30T` | 21 | low | no |
| 8 | `S27I+S30A` | 12 | low | no |
| 9 | `S27A+S30D` | 62 | low | no |
| 10 | `S27A+S30H` | 23 | low | no |

## Experimental top five

| Candidate | Experimental rank | Predicted rank | Individually explained? |
| --- | ---: | ---: | --- |
| `D4P+S27C` | 1 | 85 | no |
| `D4C+S27L` | 2 | 49 | no |
| `D4C+S27K` | 3 | 48 | no |
| `D4C+S27N` | 4 | 18 | no |
| `S27V+S30M` | 5 | 32 | no |

Candidates outside the top ten have no individual explanation. Their omission from selection can be measured; their specific biological rationale cannot be reconstructed from this batch.

## Overall rationale (original text)

> The pool concentrates changes at D4, S27, and S30. D4 directly precedes D5 in VFVDDH, so E, N, or Q generally preserves acidic or hydrogen-bonding character better than hydrophobic, basic, aromatic, or proline substitutions. S27 and S30 occur in WSRRSTIVP, where small residues minimize steric burden near W26, R28, R29, and P34. Accordingly, A, T, N, and cautiously G rank relatively well; glycine may increase backbone flexibility, while alanine removes a possible serine hydrogen bond. Acidic substitutions at 27 or 30 could complement the neighboring arginines, but that requires unprovided geometry. Bulky aromatic pairs, additional Lys/Arg clustering, and proline at S27 or S30 are disfavored. Rankings combine both substitutions and assume approximate additivity; close placements are weak without structural data. A high rank does not establish stabilization relative to wild type.

## Record-by-record evidence

The excerpts are original model text. Experimental agreement below checks the actual predicted order, not the causal validity of the proposed mechanism. Hypotheses about exposure or contacts remain unresolved.

### Rank 1: `D4E+S30A`

Experimental rank: **39/100**. Confidence: **medium**.

**Reason (model):**

> Directly from sequence, D4E retains the negative charge beside D5 and changes side-chain length by only one methylene. S30A removes the serine hydroxyl but preserves a small side chain within the compact WSRRSTIVP segment. The inferred advantage is minimal electrostatic disruption at position 4 plus low steric cost at position 30; alanine may also support a regular backbone if this segment is structured, although no secondary structure is supplied. This ranks above D4N+S30A because glutamate preserves the wild-type charge whereas asparagine does not. The opposing possibility is that adjacent D4/D5 charges are unfavorable, in which case neutralization by D4N could make the nearby alternative superior.

**Uncertainty (model):**

> The decisive missing information is D4 solvent exposure and whether its charge forms a favorable interaction. A buried or mutually repulsive D4/D5 arrangement could favor D4N, while a salt bridge or solvent-exposed acidic patch would favor D4E.

**Comparison check:**
- Predicted `D4E+S30A` over `D4N+S30A`: experimental order **agree**; score difference 0.411037; rank distance 1.

### Rank 2: `D4N+S30A`

Experimental rank: **59/100**. Confidence: **medium**.

**Reason (model):**

> Direct observations are that D4N preserves an amide-capable, similarly sized polar side chain but removes the aspartate charge, while S30A is a small substitution that removes one hydroxyl. This combination avoids bulky or strongly charge-reversing changes and therefore should impose relatively little packing strain. It is placed below D4E+S30A because preserving the native negative charge is the safer sequence-based assumption. It is placed above S27T+S30G because alanine is less conformationally permissive than glycine and may be less destabilizing in an ordered segment. Conversely, neutralizing D4 could relieve local D4/D5 electrostatic repulsion, so this candidate could plausibly outrank D4E+S30A through a nonadditive local effect.

**Uncertainty (model):**

> Unknown protonation, exposure, and interaction partners at D4 could reverse the top two placements. The rank also depends on whether S30 contributes a required side-chain hydrogen bond, in which case S30A may be more damaging than assumed.

**Comparison check:**
- Predicted `D4E+S30A` over `D4N+S30A`: experimental order **agree**; score difference 0.411037; rank distance 1.
- Predicted `D4N+S30A` over `S27T+S30G`: experimental order **reverse**; score difference -0.452148; rank distance 1.

### Rank 3: `S27T+S30G`

Experimental rank: **36/100**. Confidence: **low**.

**Reason (model):**

> Directly, S27T retains a hydroxyl and adds only a methyl group, making it the most chemically conservative S27 substitution in the pool. S30G removes the side chain entirely and avoids steric or charge crowding near R28/R29, but it also increases backbone conformational freedom. The combination is ranked above S27E+S30A because it avoids introducing a new formal charge and preserves hydroxyl chemistry at position 27. Its placement below the two D4N/E plus S30A variants reflects concern that glycine can destabilize a conformationally constrained region. If residue 30 instead lies in a tight turn or requires unusual backbone angles, glycine could be strongly favored and this candidate could become the best of the pool.

**Uncertainty (model):**

> A secondary-structure or backbone-angle assignment for residue 30 would be most informative. Glycine would be penalized in a regular structured segment but could be stabilizing in a constrained turn, potentially reversing its order relative to both S30A variants.

**Comparison check:**
- Predicted `S27T+S30G` over `S27E+S30A`: experimental order **reverse**; score difference -0.703537; rank distance 1.

### Rank 4: `S27E+S30A`

Experimental rank: **17/100**. Confidence: **low**.

**Reason (model):**

> The sequence directly places residue 27 immediately before R28 and R29. S27E therefore introduces a negative charge near two positive residues, while S30A remains small and uncharged. A favorable local electrostatic arrangement is plausible, and alanine limits the steric cost of the second mutation, but no contact geometry is supplied and sequential proximity alone does not establish a salt bridge. This candidate ranks just below S27T+S30G because S27E is a larger chemical departure from serine than threonine, despite the potentially safer alanine at position 30. If E27 can form a well-oriented interaction with either arginine, it could compensate strongly and outrank S27T+S30G; if not, the added charge may be destabilizing.

**Uncertainty (model):**

> The rank depends on the orientation and solvent exposure of E27, R28, and R29. A defined salt bridge would favor this candidate, whereas a solvent-exposed flexible cluster or unfavorable side-chain geometry would remove the proposed compensation.

**Comparison check:**
- Predicted `S27T+S30G` over `S27E+S30A`: experimental order **reverse**; score difference -0.703537; rank distance 1.

### Rank 5: `D4N+S30G`

Experimental rank: **53/100**. Confidence: **low**.

**Reason (model):**

> Directly, D4N preserves side-chain size and hydrogen-bonding capacity while neutralizing aspartate, and S30G removes the serine side chain. Neither substitution introduces bulky hydrophobes, charge reversal, or proline. This gives a low predicted steric burden, but both substitutions can alter stabilizing features: D4N removes electrostatic interactions and S30G increases backbone entropy in the unfolded state. It is ranked below S27E+S30A because glycine at position 30 is considered riskier than alanine and because the possible E27–arginine electrostatic complement is absent. It remains above D4Q+S30Q because the latter enlarges both mutated side chains. These comparisons are tentative because backbone constraint and local hydration are unknown.

**Uncertainty (model):**

> Residue 30 backbone geometry is the main uncertainty. A turn requiring glycine could improve this variant substantially, whereas regular secondary structure would magnify glycine's entropic penalty. The functional importance of the D4 negative charge is also unknown.

**Comparison check:**
- Predicted `S27E+S30A` over `D4N+S30G`: experimental order **agree**; score difference 1.056879; rank distance 1.
- Predicted `D4N+S30G` over `D4Q+S30Q`: experimental order **agree**; score difference 0.438168; rank distance 1.

### Rank 6: `D4Q+S30Q`

Experimental rank: **81/100**. Confidence: **low**.

**Reason (model):**

> Both mutations preserve polarity and hydrogen-bonding capacity, but each replaces a shorter wild-type side chain with a longer amide. D4Q also removes the negative charge adjacent to D5, while S30Q adds appreciable volume within WSRRSTIVP. The combination avoids hydrophobic exposure and extreme charge changes, supporting a relatively high rank, yet simultaneous side-chain enlargement creates more packing risk than the smaller substitutions above it. It is ranked below D4N+S30G because D4N is more size-conservative and glycine has no steric bulk, although glycine's flexibility makes that distinction uncertain. It is ranked above S27V+S30T because both glutamines retain polar interaction potential, whereas V27 removes the serine hydroxyl and introduces a hydrophobic group.

**Uncertainty (model):**

> Burial and available side-chain space at positions 4 and 30 could reverse this placement. If both sites are solvent exposed, glutamine may be well tolerated; if either is tightly packed, the added methylene and amide volume could be substantially destabilizing.

**Comparison check:**
- Predicted `D4N+S30G` over `D4Q+S30Q`: experimental order **agree**; score difference 0.438168; rank distance 1.
- Predicted `D4Q+S30Q` over `S27V+S30T`: experimental order **reverse**; score difference -1.361162; rank distance 1.

### Rank 7: `S27V+S30T`

Experimental rank: **21/100**. Confidence: **low**.

**Reason (model):**

> Directly, S30T conserves the serine hydroxyl and adds only one methyl group. S27V removes a hydroxyl and introduces a compact hydrophobic, beta-branched side chain between W26 and R28. The conservative S30 change limits the combined perturbation, while V27 could either pack favorably against nearby nonpolar groups or be unfavorable if exposed beside the arginine-rich segment. This candidate ranks above S27I+S30A because valine is smaller than isoleucine and threonine retains the native polar functionality at position 30. The alternative has alanine at 30, which may be structurally favorable, so the distinction is weak. Any compensation between positions 27 and 30 would require spatial proximity not established by the sequence alone.

**Uncertainty (model):**

> The key unknown is whether S27 is solvent exposed or participates in packing. A buried hydrophobic environment could favor V27 or even I27, while an exposed or hydrogen-bonding S27 would make both hydrophobic substitutions substantially worse.

**Comparison check:**
- Predicted `S27V+S30T` over `S27I+S30A`: experimental order **reverse**; score difference -0.235103; rank distance 1.

### Rank 8: `S27I+S30A`

Experimental rank: **12/100**. Confidence: **low**.

**Reason (model):**

> S27I replaces a small polar residue with a larger hydrophobic beta-branched side chain, whereas S30A is small and removes only the hydroxyl. Direct sequence context places I27 next to W26 and R28, creating uncertain packing and solvation consequences; no burial can be inferred. The small A30 substitution partly limits total steric expansion and could favor an ordered backbone, but it also eliminates a possible hydrogen bond. This is ranked just below S27V+S30T because isoleucine is bulkier at position 27 and alanine does not retain S30 polarity. It remains above S27A+S30D because it introduces no new formal charge. If positions 27 and 30 form a hydrophobic packing surface, however, I27/A30 could be more favorable than both nearby alternatives.

**Uncertainty (model):**

> Structural exposure at residue 27 is decisive. A hydrophobic core-facing side chain could make isoleucine stabilizing, while a solvent-facing or tightly packed site could penalize it severely. Whether S30 supplies a native hydrogen bond is also unknown.

**Comparison check:**
- Predicted `S27V+S30T` over `S27I+S30A`: experimental order **reverse**; score difference -0.235103; rank distance 1.
- Predicted `S27I+S30A` over `S27A+S30D`: experimental order **agree**; score difference 1.350648; rank distance 1.

### Rank 9: `S27A+S30D`

Experimental rank: **62/100**. Confidence: **low**.

**Reason (model):**

> S27A removes the serine hydroxyl while retaining a small side chain, so its direct steric effect should be limited. S30D introduces a short, negatively charged side chain close in sequence to R28 and R29. A favorable electrostatic interaction is plausible, but it cannot be asserted without coordinates; alternatively, the charge could disrupt local hydrogen bonding or remain fully solvent exposed. This candidate ranks above S27A+S30H because aspartate is smaller and offers clearer charge complementarity to the neighboring arginines, whereas histidine is bulkier and has state-dependent protonation. The ordering is nevertheless weak. If D30 cannot orient toward an arginine or if S30 is buried, its formal charge could make this candidate substantially less stable.

**Uncertainty (model):**

> The missing local contact geometry and pH are most important. A D30–arginine interaction would support the ranking, while burial without charge compensation would strongly penalize D30 and could place the histidine-containing alternative above it.

**Comparison check:**
- Predicted `S27A+S30D` over `S27A+S30H`: experimental order **reverse**; score difference -1.051321; rank distance 1.

### Rank 10: `S27A+S30H`

Experimental rank: **23/100**. Confidence: **low**.

**Reason (model):**

> S27A is a small, chemically simple replacement that reduces hydrogen-bonding capacity without adding steric bulk. S30H introduces a larger aromatic heterocycle whose charge depends on environment and pH. Histidine can form hydrogen bonds and may remain neutral, making it less concerning than permanent Lys/Arg additions near R28/R29, but it is less conservative than small polar substitutions. This candidate is placed below S27A+S30D because histidine is bulkier and offers less predictable electrostatic complementarity to the local arginines. It is placed above D4H+S30A because altering D4 from a constitutively negative residue to histidine is judged more disruptive than placing histidine at a native serine site. Both distinctions remain weak without exposure and pKa information.

**Uncertainty (model):**

> Local pH, histidine protonation, and S30 burial could reverse this placement. A neutral, hydrogen-bonded H30 might be well tolerated, whereas protonated H30 could create electrostatic crowding with R28/R29 and markedly reduce stability.

**Comparison check:**
- Predicted `S27A+S30D` over `S27A+S30H`: experimental order **reverse**; score difference -1.051321; rank distance 1.
- Predicted `S27A+S30H` over `D4H+S30A`: experimental order **agree**; score difference 0.699899; rank distance 1.
