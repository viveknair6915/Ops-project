"""
Unit tests for Pydantic schema validation, enum boundaries, and evidence models.
"""

import pytest
from pydantic import ValidationError
from agent.models import (
    AppResearchRecord,
    Category,
    AuthMethod,
    AccessModel,
    APIType,
    APIBreadth,
    MCPStatus,
    BuildabilityVerdict,
    EvidenceItem
)
from agent.evidence import create_evidence_item, compute_record_confidence

def test_evidence_item_creation():
    ev = create_evidence_item(
        claim="GitHub REST API supports Personal Access Tokens",
        source_url="https://docs.github.com/en/rest",
        evidence_text="Authenticate with Authorization: Bearer <TOKEN>",
        source_type="official_docs",
        confidence=0.98
    )
    assert ev.claim.startswith("GitHub REST API")
    assert ev.confidence == 0.98
    assert ev.source_type == "official_docs"
    assert ev.retrieved_at is not None

def test_app_record_valid_schema():
    ev = create_evidence_item(
        claim="Stripe supports API keys",
        source_url="https://stripe.com/docs/api",
        evidence_text="Pass secret key via Bearer token",
        source_type="official_docs"
    )
    record = AppResearchRecord(
        id=81,
        app="Stripe",
        website="stripe.com",
        category=Category.FINANCE_FINTECH,
        description="Payment infrastructure for the internet",
        auth_methods=[AuthMethod.API_KEY, AuthMethod.BEARER_TOKEN],
        self_serve=True,
        access_model=AccessModel.SELF_SERVE_FREE,
        api_types=[APIType.REST, APIType.WEBHOOKS],
        api_breadth=APIBreadth.BROAD,
        mcp_status=MCPStatus.OFFICIAL_COMPATIBLE,
        buildability=BuildabilityVerdict.EASY,
        evidence=[ev],
        confidence=0.99
    )
    assert record.app == "Stripe"
    assert record.category == Category.FINANCE_FINTECH
    assert record.self_serve is True
    assert record.buildability == BuildabilityVerdict.EASY

def test_invalid_category_fails():
    with pytest.raises(ValidationError):
        AppResearchRecord(
            id=101,
            app="FakeApp",
            website="fake.com",
            category="NonExistentCategory",  # Invalid enum
            description="Fake",
            auth_methods=[AuthMethod.API_KEY],
            evidence=[]
        )

def test_confidence_bounds():
    with pytest.raises(ValidationError):
        AppResearchRecord(
            id=102,
            app="FakeApp",
            website="fake.com",
            category=Category.CRM_SALES,
            description="Fake",
            auth_methods=[AuthMethod.API_KEY],
            evidence=[],
            confidence=1.5  # Invalid > 1.0
        )
