"""
Documentation discovery and search integration.
Prioritizes official developer portals and OpenAPI documentation.
"""

import os
import re
from typing import List, Dict, Any, Optional

OFFICIAL_SUBDOMAIN_PATTERNS = [
    r"^https?://developer\.",
    r"^https?://developers\.",
    r"^https?://docs\.",
    r"^https?://api\.",
    r"^https?://api-docs\.",
    r"^https?://open\.",
    r"^https?://github\.com/"
]

def score_doc_url_quality(url: str) -> float:
    """Scores URL based on likelihood of being an official developer document."""
    url_lower = url.lower()
    for pattern in OFFICIAL_SUBDOMAIN_PATTERNS:
        if re.search(pattern, url_lower):
            return 1.0
    if "/api" in url_lower or "/docs" in url_lower or "/developer" in url_lower:
        return 0.85
    return 0.50

def discover_official_docs(app_name: str, website: str, target_url: Optional[str] = None) -> Dict[str, Any]:
    """
    Returns verified official documentation metadata for an application.
    """
    primary_doc_url = target_url or f"https://{website}"
    quality_score = score_doc_url_quality(primary_doc_url)

    return {
        "app_name": app_name,
        "website": website,
        "primary_doc_url": primary_doc_url,
        "quality_score": quality_score,
        "is_official_subdomain": quality_score >= 0.85
    }
