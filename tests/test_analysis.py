"""
Unit tests for opportunity scoring, statistics calculations, and clustering.
"""

from agent.models import (
    AppResearchRecord,
    Category,
    AuthMethod,
    AccessModel,
    APIType,
    APIBreadth,
    MCPStatus,
    BuildabilityVerdict
)
from agent.evidence import create_evidence_item
from analysis.opportunity import calculate_opportunity_score
from analysis.statistics import calculate_dataset_statistics

def test_opportunity_scoring_easy_win():
    ev = create_evidence_item(
        claim="GitHub REST API",
        source_url="https://docs.github.com/en/rest",
        evidence_text="Official REST API docs",
        source_type="official_docs"
    )
    record = AppResearchRecord(
        id=61,
        app="GitHub",
        website="docs.github.com/rest",
        category=Category.DEV_INFRA_DATA,
        description="Version control and developer platform",
        auth_methods=[AuthMethod.PAT, AuthMethod.OAUTH2],
        self_serve=True,
        access_model=AccessModel.SELF_SERVE_FREE,
        api_types=[APIType.REST, APIType.GRAPHQL],
        api_breadth=APIBreadth.BROAD,
        mcp_status=MCPStatus.OFFICIAL,
        buildability=BuildabilityVerdict.EASY,
        docs_urls=["https://docs.github.com/en/rest"],
        evidence=[ev],
        confidence=1.0
    )

    opp = calculate_opportunity_score(record)
    assert opp.api_breadth_score == 3
    assert opp.access_simplicity_score == 3
    assert opp.docs_quality_score == 2
    assert opp.mcp_availability_score == 1
    assert opp.auth_simplicity_score == 1
    assert opp.total_score == 10
    assert opp.tier == "Easy Win"

def test_opportunity_scoring_gated_platform():
    ev = create_evidence_item(
        claim="DealCloud API",
        source_url="https://api.docs.dealcloud.com",
        evidence_text="Enterprise client access",
        source_type="official_docs"
    )
    record = AppResearchRecord(
        id=10,
        app="DealCloud",
        website="api.docs.dealcloud.com",
        category=Category.CRM_SALES,
        description="Private equity CRM",
        auth_methods=[AuthMethod.OAUTH2],
        self_serve=False,
        access_model=AccessModel.ENTERPRISE_ONLY,
        api_types=[APIType.REST],
        api_breadth=APIBreadth.MEDIUM,
        mcp_status=MCPStatus.NONE,
        buildability=BuildabilityVerdict.HARD,
        docs_urls=["https://api.docs.dealcloud.com"],
        evidence=[ev],
        confidence=0.90
    )

    opp = calculate_opportunity_score(record)
    assert opp.access_simplicity_score == 0
    assert opp.mcp_availability_score == 0
    assert opp.total_score <= 5
    assert opp.tier in ["Evaluate", "Outreach / Low Priority"]

def test_dataset_statistics_computation():
    ev = create_evidence_item(claim="API test", source_url="https://api.test", evidence_text="Test", source_type="official_docs")
    r1 = AppResearchRecord(
        id=1, app="App1", website="app1.com", category=Category.CRM_SALES, description="Test 1",
        auth_methods=[AuthMethod.OAUTH2], self_serve=True, access_model=AccessModel.SELF_SERVE_FREE,
        api_types=[APIType.REST], api_breadth=APIBreadth.BROAD, mcp_status=MCPStatus.OFFICIAL,
        buildability=BuildabilityVerdict.EASY, evidence=[ev]
    )
    r2 = AppResearchRecord(
        id=2, app="App2", website="app2.com", category=Category.FINANCE_FINTECH, description="Test 2",
        auth_methods=[AuthMethod.API_KEY], self_serve=False, access_model=AccessModel.ENTERPRISE_ONLY,
        api_types=[APIType.REST], api_breadth=APIBreadth.MEDIUM, mcp_status=MCPStatus.NONE,
        buildability=BuildabilityVerdict.HARD, evidence=[ev]
    )

    stats = calculate_dataset_statistics([r1, r2])
    assert stats["total_apps"] == 2
    assert stats["self_serve_pct"] == 50.0
    assert stats["oauth_overall_pct"] == 50.0
    assert stats["api_key_overall_pct"] == 50.0
