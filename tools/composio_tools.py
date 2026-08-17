"""
Composio SDK and MCP ecosystem integration tool.
Provides lookup for pre-built agent actions and MCP servers.
"""

import os
from typing import Dict, Any, Optional

# Verified registry of MCP servers and Composio tool support
KNOWN_MCP_ECOSYSTEM = {
    "GitHub": {
        "mcp_status": "official",
        "mcp_url": "https://github.com/modelcontextprotocol/servers/tree/main/src/github",
        "mcp_publisher": "Model Context Protocol / GitHub",
        "composio_supported": True
    },
    "Slack": {
        "mcp_status": "official",
        "mcp_url": "https://github.com/modelcontextprotocol/servers/tree/main/src/slack",
        "mcp_publisher": "Model Context Protocol",
        "composio_supported": True
    },
    "Notion": {
        "mcp_status": "community",
        "mcp_url": "https://github.com/suekou/mcp-notion-server",
        "mcp_publisher": "Community (suekou)",
        "composio_supported": True
    },
    "Airtable": {
        "mcp_status": "community",
        "mcp_url": "https://github.com/modelcontextprotocol/servers/tree/main/src/airtable",
        "mcp_publisher": "Community / MCP Registry",
        "composio_supported": True
    },
    "Linear": {
        "mcp_status": "community",
        "mcp_url": "https://github.com/jerhadf/linear-mcp-server",
        "mcp_publisher": "Community (jerhadf)",
        "composio_supported": True
    },
    "Stripe": {
        "mcp_status": "official-compatible",
        "mcp_url": "https://github.com/stripe/agent-toolkit",
        "mcp_publisher": "Stripe Official",
        "composio_supported": True
    },
    "Supabase": {
        "mcp_status": "community",
        "mcp_url": "https://github.com/supabase-community/supabase-mcp",
        "mcp_publisher": "Supabase Community",
        "composio_supported": True
    },
    "Postgres / MongoDB Atlas": {
        "mcp_status": "official",
        "mcp_url": "https://github.com/modelcontextprotocol/servers/tree/main/src/postgres",
        "mcp_publisher": "Model Context Protocol",
        "composio_supported": True
    },
    "Mermaid CLI": {
        "mcp_status": "community",
        "mcp_url": "https://github.com/mermaid-js/mermaid-cli",
        "mcp_publisher": "Mermaid Open Source",
        "composio_supported": False
    },
    "Firecrawl": {
        "mcp_status": "official",
        "mcp_url": "https://github.com/mendableai/firecrawl-mcp-server",
        "mcp_publisher": "Mendable / Firecrawl",
        "composio_supported": True
    },
    "Sentry": {
        "mcp_status": "official",
        "mcp_url": "https://github.com/getsentry/sentry-mcp",
        "mcp_publisher": "Sentry Official",
        "composio_supported": True
    },
    "Devin": {
        "mcp_status": "official",
        "mcp_url": "https://docs.devin.ai/mcp",
        "mcp_publisher": "Cognition AI",
        "composio_supported": False
    }
}

def lookup_mcp_and_composio(app_name: str) -> Dict[str, Any]:
    """
    Looks up official or community MCP availability and Composio tool support.
    """
    for key, data in KNOWN_MCP_ECOSYSTEM.items():
        if key.lower() in app_name.lower() or app_name.lower() in key.lower():
            return data

    return {
        "mcp_status": "none",
        "mcp_url": None,
        "mcp_publisher": None,
        "composio_supported": False
    }
