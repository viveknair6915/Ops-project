from typing import List, Dict, Any, Tuple, Optional
from datetime import datetime
from agent.models import (
    EvidenceItem,
    AppResearchRecord,
    AccessModel,
    MCPStatus,
    BuildabilityVerdict,
    AuthMethod
)

SOURCE_WEIGHTS = {
    "official_docs": 1.0,
    "official_github": 0.95,
    "product_docs": 0.85,
    "announcement": 0.75,
    "community": 0.60,
    "third_party": 0.50,
    "unknown": 0.30
}

def create_evidence_item(
    claim: str,
    source_url: str,
    evidence_text: str,
    source_type: str = "official_docs",
    confidence: float = 0.95
) -> EvidenceItem:
    """Creates a validated EvidenceItem with timestamp and source ranking."""
    weight = SOURCE_WEIGHTS.get(source_type, 0.7)
    adjusted_conf = min(1.0, max(0.1, confidence * weight))
    return EvidenceItem(
        claim=claim,
        source_url=source_url,
        source_type=source_type,
        evidence_text=evidence_text.strip(),
        retrieved_at=datetime.utcnow().isoformat() + "Z",
        confidence=round(adjusted_conf, 3)
    )

def compute_record_confidence(record: AppResearchRecord) -> float:
    """
    Computes overall confidence score based on:
    - Quality & count of evidence items
    - Source tier hierarchy
    - Absence of Unknown/Unclear in critical fields
    """
    if not record.evidence:
        return 0.20

    # Base evidence confidence from items
    item_confidences = [item.confidence for item in record.evidence]
    avg_evidence_conf = sum(item_confidences) / len(item_confidences)

    # Penalties for ambiguity in critical fields
    penalty = 0.0
    if AuthMethod.UNKNOWN in record.auth_methods or not record.auth_methods:
        penalty += 0.15
    if record.access_model == AccessModel.UNKNOWN:
        penalty += 0.20
    if record.mcp_status == MCPStatus.UNKNOWN:
        penalty += 0.10
    if record.buildability == BuildabilityVerdict.UNKNOWN:
        penalty += 0.15

    final_conf = max(0.10, min(0.99, avg_evidence_conf - penalty))
    return round(final_conf, 3)

def evaluate_buildability(
    access_model: AccessModel,
    auth_methods: List[AuthMethod],
    api_breadth: str,
    mcp_status: MCPStatus,
    paid_required: bool,
    partnership_required: bool,
    admin_approval_required: bool
) -> Tuple[BuildabilityVerdict, Optional[str]]:
    """
    Deterministic Buildability Rubric:
    - BLOCKED: No public API, partner-gated exclusively, or unavailable credentials.
    - HARD: Enterprise-only access, heavy sales gating, or complex restrictive governance.
    - MEDIUM: Paid subscription required, workspace admin consent required, or narrow API scope.
    - EASY: Self-serve free/trial, standard API keys/OAuth2, broad/medium API, accessible docs.
    """
    if access_model in [AccessModel.UNAVAILABLE, AccessModel.PARTNER_GATED] or partnership_required:
        return BuildabilityVerdict.BLOCKED, "Mandatory partnership or no public developer API"

    if access_model in [AccessModel.ENTERPRISE_ONLY, AccessModel.CONTACT_SALES]:
        return BuildabilityVerdict.HARD, "Enterprise tier or sales contact required for credentials"

    if admin_approval_required:
        return BuildabilityVerdict.MEDIUM, "Workspace admin approval required to install/generate keys"

    if paid_required or access_model == AccessModel.SELF_SERVE_PAID:
        return BuildabilityVerdict.MEDIUM, "Paid commercial subscription required for API credentials"

    if api_breadth == "narrow":
        return BuildabilityVerdict.MEDIUM, "Specialized or limited API endpoints"

    if AuthMethod.UNKNOWN in auth_methods or not auth_methods:
        return BuildabilityVerdict.MEDIUM, "Unclear authentication flow"

    return BuildabilityVerdict.EASY, None
