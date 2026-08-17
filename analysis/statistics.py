"""
Statistical analysis and distribution calculations for the 100 applications dataset.
"""

from typing import List, Dict, Any
from collections import Counter
from agent.models import AppResearchRecord, Category, AuthMethod, AccessModel, BuildabilityVerdict, MCPStatus

def calculate_dataset_statistics(records: List[AppResearchRecord]) -> Dict[str, Any]:
    """Calculates high-level and category-level statistical distributions."""
    total_apps = len(records)
    if total_apps == 0:
        return {}

    # 1. Auth Distribution
    auth_counts = Counter()
    for r in records:
        for m in r.auth_methods:
            auth_counts[m.value] += 1
    auth_dist = {k: round((v / total_apps) * 100, 1) for k, v in auth_counts.items()}

    # 2. Access Distribution
    access_counts = Counter(r.access_model.value for r in records)
    access_dist = {k: round((v / total_apps) * 100, 1) for k, v in access_counts.items()}
    
    self_serve_count = sum(1 for r in records if r.self_serve)
    self_serve_pct = round((self_serve_count / total_apps) * 100, 1)

    # 3. API Types Distribution
    api_counts = Counter()
    for r in records:
        for t in r.api_types:
            api_counts[t.value] += 1
    api_dist = {k: round((v / total_apps) * 100, 1) for k, v in api_counts.items()}

    # 4. MCP Distribution
    mcp_counts = Counter(r.mcp_status.value for r in records)
    mcp_dist = {k: round((v / total_apps) * 100, 1) for k, v in mcp_counts.items()}
    mcp_available_count = sum(1 for r in records if r.mcp_status in [MCPStatus.OFFICIAL, MCPStatus.OFFICIAL_COMPATIBLE, MCPStatus.COMMUNITY, MCPStatus.THIRD_PARTY])
    mcp_available_pct = round((mcp_available_count / total_apps) * 100, 1)

    # 5. Buildability Distribution
    buildability_counts = Counter(r.buildability.value for r in records)
    buildability_dist = {k: round((v / total_apps) * 100, 1) for k, v in buildability_counts.items()}

    # 6. Opportunity Score Distribution
    easy_win_count = sum(1 for r in records if r.opportunity_score and r.opportunity_score.tier == "Easy Win")
    evaluate_count = sum(1 for r in records if r.opportunity_score and r.opportunity_score.tier == "Evaluate")
    outreach_count = sum(1 for r in records if r.opportunity_score and r.opportunity_score.tier == "Outreach / Low Priority")

    # 7. Category-Level Breakdown
    category_metrics = {}
    for cat in Category:
        cat_records = [r for r in records if r.category == cat]
        cat_total = len(cat_records)
        if cat_total == 0:
            continue
        
        cat_self_serve = sum(1 for r in cat_records if r.self_serve)
        cat_oauth = sum(1 for r in cat_records if AuthMethod.OAUTH2 in r.auth_methods)
        cat_mcp = sum(1 for r in cat_records if r.mcp_status != MCPStatus.NONE and r.mcp_status != MCPStatus.UNKNOWN)
        cat_easy = sum(1 for r in cat_records if r.buildability == BuildabilityVerdict.EASY)
        cat_blocked = sum(1 for r in cat_records if r.buildability == BuildabilityVerdict.BLOCKED)
        cat_broad_api = sum(1 for r in cat_records if r.api_breadth.value == "broad")

        category_metrics[cat.value] = {
            "total_apps": cat_total,
            "self_serve_pct": round((cat_self_serve / cat_total) * 100, 1),
            "gated_pct": round(((cat_total - cat_self_serve) / cat_total) * 100, 1),
            "oauth_pct": round((cat_oauth / cat_total) * 100, 1),
            "mcp_pct": round((cat_mcp / cat_total) * 100, 1),
            "easy_pct": round((cat_easy / cat_total) * 100, 1),
            "blocked_pct": round((cat_blocked / cat_total) * 100, 1),
            "broad_api_pct": round((cat_broad_api / cat_total) * 100, 1)
        }

    return {
        "total_apps": total_apps,
        "self_serve_pct": self_serve_pct,
        "oauth_overall_pct": auth_dist.get(AuthMethod.OAUTH2.value, 0.0),
        "api_key_overall_pct": auth_dist.get(AuthMethod.API_KEY.value, 0.0),
        "mcp_available_pct": mcp_available_pct,
        "easy_win_pct": round((easy_win_count / total_apps) * 100, 1),
        "auth_distribution": auth_dist,
        "access_distribution": access_dist,
        "api_distribution": api_dist,
        "mcp_distribution": mcp_dist,
        "buildability_distribution": buildability_dist,
        "opportunity_tiers": {
            "easy_win": easy_win_count,
            "evaluate": evaluate_count,
            "outreach_low_priority": outreach_count
        },
        "category_metrics": category_metrics
    }
