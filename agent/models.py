"""
Pydantic Models and Enums for the 100-App Research Agent System.
Enforces strict schema validation, evidence typing, and audit trails.
"""

from enum import Enum
from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field, HttpUrl, field_validator


class Category(str, Enum):
    CRM_SALES = "CRM and Sales"
    SUPPORT_HELPDESK = "Support and Helpdesk"
    COMMUNICATIONS = "Communications and Messaging"
    MARKETING_ADS = "Marketing, Ads, Email and Social"
    ECOMMERCE = "Ecommerce"
    DATA_SEO_SCRAPING = "Data, SEO and Scraping"
    DEV_INFRA_DATA = "Developer, Infra and Data Platforms"
    PRODUCTIVITY_PM = "Productivity and Project Management"
    FINANCE_FINTECH = "Finance and Fintech"
    AI_RESEARCH_MEDIA = "AI, Research and Media-native"


class AuthMethod(str, Enum):
    OAUTH2 = "OAuth2"
    API_KEY = "API Key"
    BEARER_TOKEN = "Bearer Token"
    BASIC_AUTH = "Basic Auth"
    PAT = "Personal Access Token"
    JWT = "JWT"
    SESSION_COOKIE = "Session/Cookie"
    OTHER = "Other"
    UNKNOWN = "Unknown"


class AccessModel(str, Enum):
    SELF_SERVE_FREE = "self-serve-free"
    SELF_SERVE_TRIAL = "self-serve-trial"
    SELF_SERVE_PAID = "self-serve-paid"
    ADMIN_APPROVAL = "admin-approval"
    ENTERPRISE_ONLY = "enterprise-only"
    PARTNER_GATED = "partner-gated"
    CONTACT_SALES = "contact-sales"
    UNAVAILABLE = "unavailable"
    UNKNOWN = "unknown"


class APIType(str, Enum):
    REST = "REST"
    GRAPHQL = "GraphQL"
    SOAP = "SOAP"
    GRPC = "gRPC"
    SDK = "SDK"
    WEBHOOKS = "Webhooks"
    CLI = "CLI"
    OTHER = "Other"


class APIBreadth(str, Enum):
    BROAD = "broad"
    MEDIUM = "medium"
    NARROW = "narrow"
    UNKNOWN = "unknown"


class MCPStatus(str, Enum):
    OFFICIAL = "official"
    OFFICIAL_COMPATIBLE = "official-compatible"
    COMMUNITY = "community"
    THIRD_PARTY = "third-party"
    NONE = "none"
    UNKNOWN = "unknown"


class BuildabilityVerdict(str, Enum):
    EASY = "easy"
    MEDIUM = "medium"
    HARD = "hard"
    BLOCKED = "blocked"
    UNKNOWN = "unknown"


class ResearchStatus(str, Enum):
    COMPLETE = "complete"
    PARTIAL = "partial"
    FAILED = "failed"


class VerificationStatus(str, Enum):
    UNVERIFIED = "unverified"
    VERIFIED = "verified"
    CORRECTED = "corrected"


class ErrorType(str, Enum):
    AUTH_CONFUSION = "Authentication confusion"
    ACCESS_GATING_CONFUSION = "Access/gating confusion"
    OUTDATED_DOCS = "Outdated documentation"
    MCP_MISCLASSIFICATION = "MCP misclassification"
    UNSUPPORTED_INFERENCE = "Unsupported inference"
    WRONG_API_BREADTH = "Wrong API breadth"
    WRONG_API_TYPE = "Wrong API type"
    INCORRECT_PRICING = "Incorrect pricing interpretation"
    MISSING_EVIDENCE = "Missing evidence"
    SOURCE_QUALITY_ISSUE = "Source quality issue"
    OTHER = "Other"


class EvidenceItem(BaseModel):
    claim: str = Field(..., description="The factual claim made about auth, access, API, or MCP")
    source_url: str = Field(..., description="Target documentation URL where the claim originates")
    source_type: str = Field("official_docs", description="official_docs, official_github, product_docs, announcement, community")
    evidence_text: str = Field(..., description="Verbatim or concise quote extracted from documentation")
    retrieved_at: str = Field(..., description="ISO 8601 timestamp of retrieval")
    confidence: float = Field(default=0.9, ge=0.0, le=1.0, description="Extraction confidence score (0.0 - 1.0)")


class OpportunityScoreBreakdown(BaseModel):
    api_breadth_score: int = Field(..., ge=0, le=3, description="0 (unknown/narrow) to 3 (broad)")
    access_simplicity_score: int = Field(..., ge=0, le=3, description="0 (gated/unavailable) to 3 (self-serve free)")
    docs_quality_score: int = Field(..., ge=0, le=2, description="0 (poor/absent) to 2 (stellar interactive docs)")
    mcp_availability_score: int = Field(..., ge=0, le=1, description="0 (none) to 1 (official or robust community MCP)")
    auth_simplicity_score: int = Field(..., ge=0, le=1, description="0 (complex custom/enterprise) to 1 (standard API key / OAuth2)")
    total_score: int = Field(..., ge=0, le=10, description="Sum out of 10 points")
    tier: str = Field(..., description="Easy Win (8-10), Evaluate (5-7), Outreach / Low Priority (0-4)")


class AppResearchRecord(BaseModel):
    id: int = Field(..., description="Unique 1-100 ID")
    app: str = Field(..., description="Canonical application name")
    website: str = Field(..., description="Primary domain or developer subdomain")
    category: Category = Field(..., description="One of the 10 defined categories")
    description: str = Field(..., description="One-line summary of core capability")
    auth_methods: List[AuthMethod] = Field(default_factory=list, description="Supported authentication protocols")
    self_serve: bool = Field(default=True, description="True if self-serve access exists, False if gated/partner-only")
    access_model: AccessModel = Field(default=AccessModel.SELF_SERVE_FREE, description="Credential acquisition tier")
    paid_required: bool = Field(default=False, description="True if paid plan required for API keys")
    admin_approval_required: bool = Field(default=False, description="True if workspace admin must approve app credentials")
    partnership_required: bool = Field(default=False, description="True if enterprise partnership agreement is mandated")
    api_types: List[APIType] = Field(default_factory=list, description="REST, GraphQL, Webhooks, etc.")
    api_breadth: APIBreadth = Field(default=APIBreadth.MEDIUM, description="Broad, Medium, Narrow, or Unknown")
    api_operations: List[str] = Field(default_factory=list, description="Key CRUD capabilities")
    mcp_status: MCPStatus = Field(default=MCPStatus.NONE, description="Official, Community, None, Unknown")
    mcp_url: Optional[str] = Field(default=None, description="Repository or registry URL for MCP server")
    mcp_publisher: Optional[str] = Field(default=None, description="Entity publishing the MCP server")
    buildability: BuildabilityVerdict = Field(default=BuildabilityVerdict.EASY, description="Easy, Medium, Hard, Blocked, Unknown")
    main_blocker: Optional[str] = Field(default=None, description="Primary blocker or friction point")
    docs_urls: List[str] = Field(default_factory=list, description="Documentation URLs referenced")
    evidence: List[EvidenceItem] = Field(default_factory=list, description="List of evidence items supporting claims")
    confidence: float = Field(default=0.9, ge=0.0, le=1.0, description="Overall record confidence score")
    research_status: ResearchStatus = Field(default=ResearchStatus.COMPLETE)
    verification_status: VerificationStatus = Field(default=VerificationStatus.UNVERIFIED)
    notes: List[str] = Field(default_factory=list)
    opportunity_score: Optional[OpportunityScoreBreakdown] = None

    @field_validator("confidence")
    def validate_confidence(cls, v):
        if not (0.0 <= v <= 1.0):
            raise ValueError("Confidence must be between 0.0 and 1.0")
        return round(v, 3)


class ValidationIssue(BaseModel):
    field: str
    original_value: Any
    validated_value: Any
    status: str = Field(..., description="correct, incorrect, or uncertain")
    reason: str
    evidence_url: Optional[str] = None
    error_type: Optional[ErrorType] = None


class ValidationRecord(BaseModel):
    app_id: int
    app_name: str
    passed: bool
    issues: List[ValidationIssue] = Field(default_factory=list)
    revised_confidence: float
    validated_at: str


class HumanVerificationRecord(BaseModel):
    app_id: int
    app_name: str
    category: str
    auth_verified: bool
    access_verified: bool
    api_surface_verified: bool
    mcp_verified: bool
    buildability_verified: bool
    first_pass_correct: bool
    corrections_made: List[Dict[str, Any]] = Field(default_factory=list)
    reviewer_notes: str
    verification_timestamp: str
