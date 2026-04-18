"""
File: main.py
Author: Written by Loïc Martins.
Date: 2026-04-10

Description: Public entry point to launch the experiment and manage the different modules.

Input: None

Output (in results/):
    - "{prefix}subgraph.png"
    - "{prefix}report.json"
"""

# ──────────────────────────────────────────────────────────────────────────── #
# Librairies
# ──────────────────────────────────────────────────────────────────────────── #
import networkx as nx
from dotenv import load_dotenv

from configs.config import Config
from system.explorer import GraphExplorer
from system.graph_store import ScenarioGraph
from system.hypothesis_generator import HypothesisGenerator
from utils.result_exporter import save_results

print("====== Expriment starts ======\n")

# ──────────────────────────────────────────────────────────────────────────── #
# A. Set Up Config
# ──────────────────────────────────────────────────────────────────────────── #

config: Config = Config()
load_dotenv("configs/.env")  # OpenAI API Key

print("Part A | Set Up Configurations | Done\n")

# ──────────────────────────────────────────────────────────────────────────── #
# B. Experiment Loop
# ──────────────────────────────────────────────────────────────────────────── #

print("Part B | Experiment Loop | Start\n")

for scenario_id in range(0, len(config.scenario_paths)):
    print(f"====== Scenario {scenario_id + 1} - Experiment Starts ======")
    print(f"Scenario {scenario_id + 1} | Start\n")
    config.scenario_id = scenario_id

    # ──────────────────────────────────────────────────────────────────────────── #
    # Step 1: Load Scenario Graph
    # ──────────────────────────────────────────────────────────────────────────── #
    # Load the specific Scenario Graph
    print(f"Scenario {scenario_id + 1} | Step 1 | Load Scenario Graph | Start")
    graph: ScenarioGraph = ScenarioGraph.from_scenario_json(
        config.scenario_paths[scenario_id]
    )
    print(f"Scenario {scenario_id + 1} | Step 1 | Load Scenario Graph | Done\n")

    # ──────────────────────────────────────────────────────────────────────────── #
    # Step 2: Graph Exploration Module
    # ──────────────────────────────────────────────────────────────────────────── #
    # Orchestrate: seed → expand → score → prune → repeat for max_steps or until budget exhausted

    # ── 2.1. Build Graph Explorer Class ───────────────────────────────────────── #
    print(f"Scenario {scenario_id + 1} | Step 2.1 | Build Graph Explorer Class | Start")
    graph_explorer: GraphExplorer = GraphExplorer(config=config, graph=graph)
    print(
        f"Scenario {scenario_id + 1} | Step 2.1 | Build Graph Explorer Class | Done\n"
    )

    # ── 2.2. Run the Graph Exploration Module ───────────────────────────────── #
    print(
        f"Scenario {scenario_id + 1} | Step 2.2 | Run the Graph Exploration Module | Start"
    )
    graph_explorer_outputs: tuple[nx.MultiDiGraph, list[dict]] = graph_explorer.run()
    evidence_subgraph, reasoning_paths = graph_explorer_outputs
    print(
        f"Scenario {scenario_id + 1} | Step 2.2 | Run the Graph Exploration Module | Done\n"
    )

    # ──────────────────────────────────────────────────────────────────────────── #
    # Step 3: Hypotheses Generation
    # ──────────────────────────────────────────────────────────────────────────── #
    # Generate hypotheses based on the evidence subgraph and the reasoning paths

    # ── 3.1. Build Hypothesis Generator Class ─────────────────────────────────── #
    print(
        f"Scenario {scenario_id + 1} | Step 3.1 | Build Hypothesis Generator Class | Start"
    )
    hypotheses_generator: HypothesisGenerator = HypothesisGenerator(config=config)
    print(
        f"Scenario {scenario_id + 1} | Step 3.1 | Build Hypothesis Generator Class | Done\n"
    )

    # ── 3.2. Run the Hypotheses Generation Module ─────────────────────────────── #

    print(
        f"Scenario {scenario_id + 1} | Step 3.2 | Run the Hypotheses Generation Module | Start"
    )
    hypotheses: list[dict] = hypotheses_generator.generate(
        query=config.analyst_query["text"],
        reasoning_paths=reasoning_paths,
        subgraph=evidence_subgraph,
    )
    print(
        f"Scenario {scenario_id + 1} | Step 3.2 | Run the Hypotheses Generation Module | Done\n"
    )

    # ──────────────────────────────────────────────────────────────────────────── #
    # Step 4: Save Results
    # ──────────────────────────────────────────────────────────────────────────── #
    print(f"Scenario {scenario_id + 1} | Step 4 | Save Results | Start")
    save_results(
        results_path=config.results_path,
        scenario_id=scenario_id,
        query_text=config.analyst_query["text"],
        reasoning_paths=reasoning_paths,
        subgraph=evidence_subgraph,
        hypotheses=hypotheses,
    )
    print(f"Scenario {scenario_id + 1} | Step 4 | Save Results | End\n")

    print(
        f"Scenario {scenario_id + 1} - Experiment is completed | Results are available: {config.results_path}"
    )
    print(f"====== Scenario {scenario_id + 1} Experiment Completed ======\n\n")

print("====== Expriment Completed ======")
