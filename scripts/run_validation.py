"""
CLI script to run Step 2: Automated Validation & Adversarial QA.
"""

import json
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from agent.models import AppResearchRecord
from agent.orchestrator import PipelineOrchestrator

def main():
    raw_path = os.path.join("data", "raw_results.json")
    if not os.path.exists(raw_path):
        print(f"Error: {raw_path} not found. Please run run_research.py first.")
        sys.exit(1)

    with open(raw_path, "r", encoding="utf-8") as f:
        raw_json = json.load(f)

    records = [AppResearchRecord(**item) for item in raw_json]
    orchestrator = PipelineOrchestrator(data_dir="data")

    print(f"Validating {len(records)} research records...")
    validated, errors = orchestrator.run_validation_pass(records)

    with open(os.path.join("data", "validated_results.json"), "w", encoding="utf-8") as f:
        json.dump([r.model_dump() for r in validated], f, indent=2)

    with open(os.path.join("data", "error_log.json"), "w", encoding="utf-8") as f:
        json.dump(errors, f, indent=2)

    print(f"Validation complete. Identified {len(errors)} issues across records.")
    print("Saved results to data/validated_results.json and data/error_log.json")

if __name__ == "__main__":
    main()
