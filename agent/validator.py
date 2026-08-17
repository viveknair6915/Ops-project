"""
Validation Agent and Adversarial Quality Assurance Auditor.
Detects discrepancies, unverified claims, MCP confusion, and rubric violations.
"""

from typing import List, Tuple
from datetime import datetime
from agent.models import (
    AppResearchRecord,
    ValidationRecord,
    ValidationIssue,
    ErrorType,
    MCPStatus,
    AccessModel,
    BuildabilityVerdict,
    AuthMethod
)

class AppValidator:
    """Validates research records and identifies errors or misclassifications."""

    def __init__(self):
        pass

    def validate_record(self, record: AppResearchRecord) -> ValidationRecord:
        """Audits a single AppResearchRecord against evidence and rubric rules."""
        issues: List[ValidationIssue] = []

        # 1. Check MCP misclassification (Community vs Official)
        if record.mcp_status == MCPStatus.OFFICIAL and record.mcp_publisher and "community" in record.mcp_publisher.lower():
            issues.append(
                ValidationIssue(
                    field="mcp_status",
                    original_value=record.mcp_status.value,
                    validated_value=MCPStatus.COMMUNITY.value,
                    status="incorrect",
                    reason=f"MCP publisher '{record.mcp_publisher}' indicates community maintenance, not first-party official support.",
                    evidence_url=record.mcp_url,
                    error_type=ErrorType.MCP_MISCLASSIFICATION
                )
            )

        # 2. Check Credential Gating vs API Existence Confusion
        if record.access_model == AccessModel.SELF_SERVE_FREE and record.paid_required:
            issues.append(
                ValidationIssue(
                    field="access_model",
                    original_value=record.access_model.value,
                    validated_value=AccessModel.SELF_SERVE_PAID.value,
                    status="incorrect",
                    reason="Application requires paid subscription for API access; cannot be self-serve-free.",
                    error_type=ErrorType.ACCESS_GATING_CONFUSION
                )
            )

        if record.partnership_required and record.self_serve:
            issues.append(
                ValidationIssue(
                    field="self_serve",
                    original_value=True,
                    validated_value=False,
                    status="incorrect",
                    reason="Partnership-gated access requires manual enterprise approval and is not self-serve.",
                    error_type=ErrorType.ACCESS_GATING_CONFUSION
                )
            )

        # 3. Check Rubric Compliance for Buildability
        if record.access_model in [AccessModel.ENTERPRISE_ONLY, AccessModel.CONTACT_SALES] and record.buildability == BuildabilityVerdict.EASY:
            issues.append(
                ValidationIssue(
                    field="buildability",
                    original_value=record.buildability.value,
                    validated_value=BuildabilityVerdict.HARD.value,
                    status="incorrect",
                    reason="Enterprise or sales-gated platforms require human outreach and cannot be rated 'easy'.",
                    error_type=ErrorType.UNSUPPORTED_INFERENCE
                )
            )

        if (record.access_model in [AccessModel.UNAVAILABLE, AccessModel.PARTNER_GATED] or record.partnership_required) and record.buildability != BuildabilityVerdict.BLOCKED:
            issues.append(
                ValidationIssue(
                    field="buildability",
                    original_value=record.buildability.value,
                    validated_value=BuildabilityVerdict.BLOCKED.value,
                    status="incorrect",
                    reason="Unavailable APIs or strict partner gating mandate a 'blocked' buildability verdict.",
                    error_type=ErrorType.UNSUPPORTED_INFERENCE
                )
            )

        # 4. Check Evidence Exists
        if not record.evidence or len(record.evidence) == 0:
            issues.append(
                ValidationIssue(
                    field="evidence",
                    original_value=None,
                    validated_value="Evidence required",
                    status="incorrect",
                    reason="Zero evidence items attached to research record.",
                    error_type=ErrorType.MISSING_EVIDENCE
                )
            )

        passed = len(issues) == 0
        revised_confidence = record.confidence
        if not passed:
            revised_confidence = max(0.40, round(record.confidence - (0.10 * len(issues)), 3))

        return ValidationRecord(
            app_id=record.id,
            app_name=record.app,
            passed=passed,
            issues=issues,
            revised_confidence=revised_confidence,
            validated_at=datetime.utcnow().isoformat() + "Z"
        )
