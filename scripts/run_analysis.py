"""
CLI script to run Step 3: Statistical Analysis, Clustering, and Opportunity Scoring.
"""

import json
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from agent.models import AppResearchRecord
from analysis.statistics import calculate_dataset_statistics
from analysis.patterns import generate_headline_findings
from analysis.clustering import cluster_applications

def main():
    final_path = os.path.join("data", "final_results.json")
    if not os.path.exists(final_path):
        print(f"Error: {final_path} not found. Run generate_100_apps_dataset.py first.")
        sys.exit(1)

    with open(final_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    records = [AppResearchRecord(**d) for d in data]

    stats = calculate_dataset_statistics(records)
    findings = generate_headline_findings(records, stats)
    clusters = cluster_applications(records)

    analysis_output = {
        "statistics": stats,
        "headline_findings": findings,
        "clusters": clusters
    }

    out_file = os.path.join("data", "analysis_summary.json")
    with open(out_file, "w", encoding="utf-8") as f:
        json.dump(analysis_output, f, indent=2)

    print("=== 100-APP RESEARCH ANALYTICS SUMMARY ===")
    print(f"Total Applications: {stats['total_apps']}")
    print(f"Self-Serve Access: {stats['self_serve_pct']}%")
    print(f"OAuth2 Adoption: {stats['oauth_overall_pct']}%")
    print(f"API Key Support: {stats['api_key_overall_pct']}%")
    print(f"MCP Availability: {stats['mcp_available_pct']}%")
    print(f"Easy Wins: {stats['opportunity_tiers']['easy_win']} apps ({stats['easy_win_pct']}%)")
    print(f"Evaluate: {stats['opportunity_tiers']['evaluate']} apps")
    print(f"Outreach Required: {stats['opportunity_tiers']['outreach_low_priority']} apps")
    print("\nHeadline Findings:")
    for f in findings:
        print(f"- {f['headline']} [{f['metric']}]")

if __name__ == "__main__":
    main()
