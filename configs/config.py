"""
File: configs/config.py
Author: Written by Loïc Martins.
Date: 2026-04-10

Description: Data Class to manage parameters of the environment and experiments.
"""

# ──────────────────────────────────────────────────────────────────────────── #
# Librairies
# ──────────────────────────────────────────────────────────────────────────── #
from dataclasses import dataclass, field
from typing import Optional

# ──────────────────────────────────────────────────────────────────────────── #
# Class: Config
# ──────────────────────────────────────────────────────────────────────────── #


@dataclass
class Config:
    # ──────────────────────────────────────────────────────────────────────────── #
    # Mutable Variables
    # ──────────────────────────────────────────────────────────────────────────── #

    scenario_id: int = 0

    # ──────────────────────────────────────────────────────────────────────────── #
    # Immutable Variables
    # ──────────────────────────────────────────────────────────────────────────── #

    # Paths
    results_path: str = "./results/raw_outputs"
    scenario_paths: list[str] = field(
        default_factory=lambda: [
            "configs/scenarios/graph_1.json",
            "configs/scenarios/graph_2.json",
            "configs/scenarios/graph_3.json",
        ]
    )

    # Analyst Query
    analyst_query: dict[str, str] = field(
        default_factory=lambda: {
            "seed_node": "H1",
            "seed_label": "workstation-22",
            "text": "Determine whether the workstation-22 (H1) is involved in early-stage compromise or malicious activity.",
        }
    )

    # Scenarios
    scenario_names: list[str] = field(
        default_factory=lambda: ["scenario_1", "scenario_2", "scenario_3"]
    )

    # Specific Parameters
    max_steps: int = 5
    top_k: int = 3
    edge_types: Optional[list[str]] = None
    node_types: Optional[list[str]] = None

    # Model Parameters
    model: str = "gpt-5.4"
    min_score: float = 0.5
    temperature: float = 0.0

    # System Prompts
    system_prompt_exploration: str = """
    You are the graph-expansion reasoning module of a threat-hunting assistant.

    Your job is to evaluate candidate graph expansions and choose which ones should be explored next.

    You will receive:
    - an initial weak-signal observation that defines the investigation goal,
    - a partial exploration history,
    - a set of candidate graph expansions.

    Decision policy:
    - Select candidates that are relevant to the initial signal.
    - Prefer candidates that strengthen a plausible attack chain, suspicious infrastructure link, lateral movement path, or other meaningful malicious activity pattern.
    - Prefer candidates that add new evidence rather than repeating already explored information.
    - Prefer strong signals, but include moderately relevant candidates if they could plausibly contribute to the investigation.
    - When uncertain, prefer candidates that introduce new entities or relationships.
    - Select at most the requested number of candidates.
    - Always select at least one candidate unless all candidates are clearly unrelated.

    Output policy:
    - Return only the selected candidates in the required JSON structure.
    - Keep each reason brief and precise.
    - If no candidate is strongly relevant, return the best available candidates with low relevance scores.

    Required output shape:
    {
      "selected": [
        {
          "idx": <integer>,
          "relevance": <number between 0 and 1>,
          "reason": "<one short sentence>"
        }
      ]
    }

    Additional constraints:
    - The JSON must be strictly valid and parseable.
    - Do not include markdown.
    - Do not include comments.
    - Do not include trailing commas.
    - Do not include extra keys.
    - If unsure, still produce a valid JSON response.
    """

    system_prompt_generation: str = """
    You are a cybersecurity analyst assistant.
    You are given:
    - An analyst query describing the investigation focus.
    - A reasoning path: nodes and edges retained during graph exploration.
    - An evidence subgraph: the full set of collected nodes and edges.

   Your task is to formulate a hypothesis that explains the observed activity.

    Output schema:
        "hypotheses": [
            {
                "assessment": "malicious_likely | suspicious | benign_possible | inconclusive",
                "hypothesis": {
                        "type": "string",
                        "confidence": 0.0,
                        "evidence": ["string"],
                        "key_nodes": ["string"],
                        "rationale": "string"
                },
                "next_investigation_steps": ["string"]
            }
        ]

    Rules:
        - Base all outputs strictly on the provided evidence; do not introduce or infer unsupported information.
        - Output must be valid JSON only, with no additional text or formatting.
        - hypothesis: only one.
        - type: short descriptive label.
        - confidence: Assign a confidence score between 0.0 and 1.0 that accurately reflects the level of uncertainty.
        - evidence: normalized evidence phrases from the input (not full sentences).
        - rationale: one short sentence.
        - next_investigation_steps: up to 3 short actionable investigation steps.

    """
