from __future__ import annotations

from typing import Mapping


def build_profile_prompt(metadata: Mapping[str, str], candidate: str) -> str:
    """Render a prompt containing exactly one candidate and no measurements."""
    return f"""You are an expert computational biologist evaluating one multi-mutant for a protein-stability assay.

Assay context:
- UniProt ID: {metadata.get("uniprot_id", "")}
- Primary task class: {metadata.get("primary_task_class", "")}
- Fitness type: {metadata.get("fitness_type", "")}
- Readout subclass: {metadata.get("readout_subclass", "")}

Wild-type sequence:
{metadata.get("wildtype_sequence", "")}

Candidate:
{candidate}

Analyze only this candidate. Do not compare it with other candidates and do not invent experimental measurements.

Write a concise three-sentence biophysical profile:
1. Describe the structural and chemical consequences of the substitutions, including charge, polarity, steric bulk, backbone flexibility, secondary-structure propensity, and likely packing effects.
2. Evaluate plausible epistatic interactions among the substitutions, including compensation, aggravation, or approximate independence.
3. Conclude with the likely effect on folding/thermodynamic stability and provide an integer stability score from 1 to 10, where 1 is destructive and 10 is highly preserved or improved.

Return JSON only:
{{
  "profile": "<exactly three concise sentences>",
  "stability_score": <integer from 1 to 10>
}}"""


def build_pairwise_prompt(
    metadata: Mapping[str, str],
    candidate_a: str,
    profile_a: str,
    candidate_b: str,
    profile_b: str,
) -> str:
    """Render a focused two-candidate comparison prompt."""
    return f"""You are judging two multi-mutants for the following protein-stability assay.

Assay context:
- Primary task class: {metadata.get("primary_task_class", "")}
- Fitness type: {metadata.get("fitness_type", "")}
- Readout subclass: {metadata.get("readout_subclass", "")}

Candidate A:
{candidate_a}

Profile A:
{profile_a}

Candidate B:
{candidate_b}

Profile B:
{profile_b}

Based strictly on these profiles, decide which candidate is more likely to maximize the assay's stability-related fitness readout. Consider packing, charge compatibility, secondary-structure disruption, flexibility, aggregation risk, and epistatic compensation.

You must choose exactly one candidate.

Return JSON only:
{{
  "reasoning": "<brief comparison>",
  "winner": "<exact candidate string copied from Candidate A or Candidate B>"
}}"""
