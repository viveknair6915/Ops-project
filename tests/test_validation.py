"""
Unit tests for Validator discrepancy detection, anti-hallucination, and rubric checks.
"""

from agent.models import (
    AppResearchRecord,
    Category,
    AuthMethod,
    AccessModel,
    APIType,
    APIBreadth,
    MCPStatus,
    BuildabilityVerdict,
    ErrorType
)
from agent.validator import AppValidator
from agent.evidence import create_evidence_item

def test_validator_catches_community_mcp_mislabelled_as_official():
    validator = AppValidator()
    ev = create_evidence_item(
        claim="Notion MCP Server",
        source_url="https://github.com/suekou/mcp-notion-server",
        evidence_text="Community server for Notion",
        source_type="community"
    )
    record = AppResearchRecord(
        id=71,
        app="Notion",
        website="developers.notion.com",
        category=Category.PRODUCTIVITY_PM,
        description="Workspace tool",
        auth_methods=[AuthMethod.BEARER_TOKEN],
        self_serve=True,
        access_model=AccessModel.SELF_SERVE_FREE,
        api_types=[APIType.REST],
        api_breadth=APIBreadth.BROAD,
        mcp_status=MCPStatus.OFFICIAL, # Mistakenly marked as official
        mcp_publisher="Community (suekou)",
        buildability=BuildabilityVerdict.EASY,
        evidence=[ev],
        confidence=0.90
    )

    val_res = validator.validate_record(record)
    assert not val_res.passed
    assert any(i.error_type == ErrorType.MCP_MISCLASSIFICATION for i in val_res.issues)
    assert val_res.issues[0].validated_value == "community"

def test_validator_catches_enterprise_gating_conflict():
    validator = AppValidator()
    ev = create_evidence_item(
        claim="PitchBook API",
        source_url="https://pitchbook.com",
        evidence_text="Enterprise contract required",
        source_type="official_docs"
    )
    record = AppResearchRecord(
        id=90,
        app="PitchBook",
        website="pitchbook.com",
        category=Category.FINANCE_FINTECH,
        description="Financial data",
        auth_methods=[AuthMethod.API_KEY],
        self_serve=False,
        access_model=AccessModel.ENTERPRISE_ONLY,
        api_types=[APIType.REST],
        api_breadth=APIBreadth.BROAD,
        mcp_status=MCPStatus.NONE,
        buildability=BuildabilityVerdict.EASY, # Error: Enterprise only cannot be 'easy'
        evidence=[ev],
        confidence=0.90
    )

    val_res = validator.validate_record(record)
    assert not val_res.passed
    assert any(i.field == "buildability" for i in val_res.issues)
    assert val_res.issues[0].validated_value == "hard"
