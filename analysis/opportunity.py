"""
Explainable Opportunity Scoring Engine.
Calculates a research-derived 0-10 readiness score:
- API Breadth: 0-3
- Access Simplicity: 0-3
- Docs Quality: 0-2
- MCP Availability: 0-1
- Auth Simplicity: 0-1
"""

from typing import Dict, Any
from agent.models import (
    AppResearchRecord,
    OpportunityScoreBreakdown,
    AccessModel,
    APIBreadth,
    MCPStatus,
    AuthMethod
)

def calculate_opportunity_score(record: AppResearchRecord) -> OpportunityScoreBreakdown:
    """Calculates the deterministic 10-point opportunity score for an application."""
    
    # 1. API Breadth (0-3)
    if record.api_breadth == APIBreadth.BROAD:
        breadth_score = 3
    elif record.api_breadth == APIBreadth.MEDIUM:
        breadth_score = 2
    elif record.api_breadth == APIBreadth.NARROW:
        breadth_score = 1
    else:
        breadth_score = 0

    # 2. Access Simplicity (0-3)
    if record.access_model == AccessModel.SELF_SERVE_FREE:
        access_score = 3
    elif record.access_model in [AccessModel.SELF_SERVE_TRIAL, AccessModel.SELF_SERVE_PAID]:
        access_score = 2
    elif record.access_model in [AccessModel.ADMIN_APPROVAL, AccessModel.CONTACT_SALES]:
        access_score = 1
    else: # enterprise-only, partner-gated, unavailable, unknown
        access_score = 0

    # 3. Docs Quality (0-2)
    has_official_docs = any(item.source_type == "official_docs" for item in record.evidence)
    if has_official_docs and len(record.docs_urls) >= 1:
        docs_score = 2
    elif len(record.docs_urls) >= 1:
        docs_score = 1
    else:
        docs_score = 0

    # 4. MCP Availability (0-1)
    if record.mcp_status in [MCPStatus.OFFICIAL, MCPStatus.OFFICIAL_COMPATIBLE, MCPStatus.COMMUNITY, MCPStatus.THIRD_PARTY]:
        mcp_score = 1
    else:
        mcp_score = 0

    # 5. Auth Simplicity (0-1)
    simple_auths = {AuthMethod.API_KEY, AuthMethod.PAT, AuthMethod.BEARER_TOKEN, AuthMethod.OAUTH2}
    if any(m in simple_auths for m in record.auth_methods):
        auth_score = 1
    else:
        auth_score = 0

    total = breadth_score + access_score + docs_score + mcp_score + auth_score

    if total >= 8:
        tier = "Easy Win"
    elif total >= 5:
        tier = "Evaluate"
    else:
        tier = "Outreach / Low Priority"

    return OpportunityScoreBreakdown(
        api_breadth_score=breadth_score,
        access_simplicity_score=access_score,
        docs_quality_score=docs_score,
        mcp_availability_score=mcp_score,
        auth_simplicity_score=auth_score,
        total_score=total,
        tier=tier
    )
