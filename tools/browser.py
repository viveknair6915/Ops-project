import urllib.request
import urllib.error
import re
from typing import Optional, Dict, Any

DEFAULT_HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36 AIProductOpsAgent/1.0"
}

def clean_html_to_text(html: str) -> str:
    """Extracts readable text from HTML by removing scripts, styles, and markup."""
    text = re.sub(r"<script.*?</script>", "", html, flags=re.DOTALL | re.IGNORECASE)
    text = re.sub(r"<style.*?</style>", "", text, flags=re.DOTALL | re.IGNORECASE)
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text

def fetch_page_content(url: str, timeout: float = 10.0) -> Dict[str, Any]:
    """
    Safely fetches a web page using Python standard library with timeout and error handling.
    """
    try:
        req = urllib.request.Request(url, headers=DEFAULT_HEADERS)
        with urllib.request.urlopen(req, timeout=timeout) as response:
            status_code = response.getcode()
            charset = response.headers.get_content_charset() or "utf-8"
            html = response.read().decode(charset, errors="ignore")
            raw_text = clean_html_to_text(html)
            return {
                "success": True,
                "status_code": status_code,
                "url": url,
                "content": raw_text[:5000],
                "error": None
            }
    except Exception as e:
        return {
            "success": False,
            "status_code": None,
            "url": url,
            "content": "",
            "error": str(e)
        }

