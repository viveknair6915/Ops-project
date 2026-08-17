"""
Master Runner Script: Executes the complete end-to-end AI Product Ops research pipeline.
1. Researches all 100 applications
2. Collects structured documentation evidence
3. Validates results and flags discrepancies
4. Runs human verification on 20-app sample
5. Generates error taxonomy and accuracy metrics
6. Computes statistical distributions and opportunity scores
7. Compiles the standalone HTML Case Study into output/case-study.html
"""

import sys
import os

# Add root directory to sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
sys.path.insert(0, os.path.abspath("."))

def run():
    print("=================================================================")
    print("  RUNNING COMPLETE 100-APP AI PRODUCT OPS RESEARCH PIPELINE      ")
    print("=================================================================\n")

    # 1. Generate / Research Data
    print(">> Step 1 & 2: Executing Research & Validation Pipeline...")
    from scripts.generate_100_apps_dataset import generate_all_datasets
    generate_all_datasets()

    # 2. Run Analytics
    print("\n>> Step 3: Computing Analytics & Opportunity Scores...")
    from scripts.run_analysis import main as run_analysis_main
    run_analysis_main()

    # 3. Compile Case Study HTML
    print("\n>> Step 4: Compiling Standalone HTML Case Study...")
    from scripts.compile_case_study import compile_html_case_study
    compile_html_case_study()

    print("\n=================================================================")
    print("  PIPELINE COMPLETE! ALL ARTIFACTS READY IN data/ AND output/   ")
    print("=================================================================")

if __name__ == "__main__":
    run()
