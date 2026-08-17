"""
CLI script to run Step 1: Research Agent.
Supports filtering by app name, category, or re-running full catalog.
"""

import argparse
import json
import os
import sys

# Ensure project root is in sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from agent.researcher import AppResearcher
from agent.orchestrator import PipelineOrchestrator
from scripts.generate_100_apps_dataset import APPS_KNOWLEDGE_BASE

def main():
    parser = argparse.ArgumentParser(description="Run App Research Agent")
    parser.add_argument("--app", type=str, help="Specific app name to research")
    parser.add_argument("--category", type=str, help="Specific category to research")
    parser.add_argument("--force", action="store_true", help="Force cache invalidation")
    args = parser.parse_args()

    orchestrator = PipelineOrchestrator(data_dir="data")
    apps = orchestrator.load_apps_catalog()

    if args.app:
        apps = [a for a in apps if a["app"].lower() == args.app.lower()]
    if args.category:
        apps = [a for a in apps if a["category"].lower() == args.category.lower()]

    print(f"Running research for {len(apps)} app(s)...")
    results = orchestrator.run_first_pass(apps, APPS_KNOWLEDGE_BASE)

    out_path = os.path.join("data", "raw_results.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump([r.model_dump() for r in results], f, indent=2)

    print(f"Research complete. Saved {len(results)} records to {out_path}")

if __name__ == "__main__":
    main()
