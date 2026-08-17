"""
Clustering and Archetype Classification for the 100 Apps Dataset.
"""

from typing import List, Dict, Any
from agent.models import AppResearchRecord, BuildabilityVerdict, AccessModel, AuthMethod

def cluster_applications(records: List[AppResearchRecord]) -> Dict[str, List[Dict[str, Any]]]:
    """Clusters applications into four actionable archetypes."""
    clusters = {
        "Developer Self-Serve Champions": [],
        "High-Value SaaS with OAuth Overhead": [],
        "Gated Enterprise & Regulated Platforms": [],
        "Emerging Tools & AI-Native Adapters": []
    }

    for r in records:
        app_summary = {
            "id": r.id,
            "app": r.app,
            "category": r.category.value,
            "buildability": r.buildability.value,
            "access_model": r.access_model.value,
            "score": r.opportunity_score.total_score if r.opportunity_score else 0
        }

        if r.category.value == "Developer, Infra and Data Platforms" or (r.self_serve and r.buildability == BuildabilityVerdict.EASY and AuthMethod.API_KEY in r.auth_methods):
            clusters["Developer Self-Serve Champions"].append(app_summary)
        elif r.buildability in [BuildabilityVerdict.HARD, BuildabilityVerdict.BLOCKED] or r.access_model in [AccessModel.ENTERPRISE_ONLY, AccessModel.PARTNER_GATED, AccessModel.CONTACT_SALES]:
            clusters["Gated Enterprise & Regulated Platforms"].append(app_summary)
        elif r.category.value in ["AI, Research and Media-native", "Data, SEO and Scraping"] and r.api_breadth.value in ["narrow", "medium"]:
            clusters["Emerging Tools & AI-Native Adapters"].append(app_summary)
        else:
            clusters["High-Value SaaS with OAuth Overhead"].append(app_summary)

    return clusters
