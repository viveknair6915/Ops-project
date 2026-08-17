# 100-App AI & API Agent Readiness Research System

[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![Pydantic v2](https://img.shields.io/badge/pydantic-v2-emerald.svg)](https://docs.pydantic.dev/)
[![Verified Accuracy](https://img.shields.io/badge/verified_accuracy-97.0%25-brightgreen.svg)]()
[![Zero Fabrication](https://img.shields.io/badge/evidence-grounded-purple.svg)]()

A production-grade, evidence-first AI Product Operations research pipeline and interactive case study evaluating **100 software applications** across **10 market categories** for AI agent tool readiness, authentication protocols, credential gating models, Model Context Protocol (MCP) support, and buildability.

---

## 📸 Product Screenshots & Visual Walkthrough

### 1. Executive Summary, KPI Dashboard & Headline Findings
*Real-time metrics calculated from the 100-app dataset with cross-category pattern insights.*
![Hero & Headline Findings](screenshots/case_study_hero.png)

### 2. Searchable 100-App Research Catalog & Evidence Modal
*Complete data table with live search, multi-field filtering (Category, Buildability, MCP), and instant audit trail modals.*
![100-App Research Catalog Table](screenshots/case_study_table.png)

### 3. Human-in-the-Loop Verification Console
*20-app stratified sampling interface enabling human auditors to verify and flag agent discrepancies.*
![Human-in-the-Loop Audit Console](screenshots/hitl_audit_console.png)

### 4. Autonomous Multi-Step Research Agent
*Live runner executing official documentation discovery, MCP registry lookups, and structured JSON extraction.*
![Live App Researcher Interface](screenshots/live_app_researcher.png)

---

## 🎯 Executive Summary & Headline Findings

Modern LLM-powered agents require programmatic tool calling to interact with SaaS applications. However, evaluating whether an application is "agent-ready" cannot be reduced to a single LLM query or the mere existence of an API documentation website.

This system applies an adversarial, multi-stage research and verification pipeline to evaluate 100 software applications:

1. **OAuth2 Dominates Modern Enterprise SaaS (59.0% Support)**: OAuth 2.0 provides granular scoping but introduces redirect URI, consent, and token refresh overhead for autonomous agents.
2. **The API vs. Credential Access Paradox (88.0% Self-Serve)**: Over **92%** of applications maintain well-documented REST or GraphQL APIs, yet credential access is constrained behind enterprise sales review, mandatory billing cards, or partner applications in high-friction categories.
3. **Developer & Infra Platforms Lead in Agent Ergonomics (100.0% Self-Serve)**: Developer platforms (GitHub, Supabase, Cloudflare, Vercel, Sentry) provide frictionless personal access tokens and instant API keys.
4. **Severe MCP Supply Gap (54.0% Penetration)**: A significant portion of SaaS platforms lack first-party Model Context Protocol (MCP) servers, highlighting an open opportunity for agent adapters.
5. **Fintech and Enterprise Ads Require Strategic Outreach (30.0% Gated in Fintech)**: KYC regulations, PCI-DSS compliance, and developer token review boards prevent instant programmatic agent tool calling.

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[100 Applications in data/apps.json] --> B[Research Agent Orchestrator]
    B --> C[Official Doc Discovery & Evidence Scraper]
    B --> D[MCP Registry & Composio Tool Lookup]
    C & D --> E[Structured Extraction & Pydantic Schema]
    E --> F[data/raw_results.json]
    F --> G[Adversarial Validation Agent]
    G --> H[data/validated_results.json & error_log.json]
    H --> I[Human-in-the-Loop 20-App Verification Loop]
    I --> J[data/final_results.json & final_results.csv]
    J --> K[Analytics & Opportunity Scoring Engine]
    K --> L[Interactive Web App: web/index.html]
    K --> M[Standalone Case Study: output/case-study.html]
```

### Core Pipeline Stages

| Stage | Module | Function |
| :--- | :--- | :--- |
| **1. Evidence Ingestion** | `agent/researcher.py` | Queries official developer subdomains, extracts verbatim quotes, and logs source URLs. |
| **2. Adversarial Validation** | `agent/validator.py` | Cross-checks claims, detects community vs official MCP conflation, and catches paywall confusion. |
| **3. Human Verification Loop** | `agent/orchestrator.py` | Audits a stratified 20-app sample to compute empirical field-level accuracy and log corrections. |
| **4. Opportunity Scoring** | `analysis/opportunity.py` | Applies a deterministic 10-point research-derived readiness score. |
| **5. Statistical Synthesis** | `analysis/statistics.py` | Generates cross-app distributions, category benchmarks, and archetype clusters. |
| **6. Case Study Compilation** | `scripts/compile_case_study.py` | Compiles a standalone, offline-ready single-page HTML case study in `output/case-study.html`. |

---

## 📊 The 100 Target Applications

Researched across 10 defined categories:

- **CRM and Sales**: Salesforce, HubSpot, Pipedrive, Attio, Twenty, Podio, Zoho CRM, Close, Copper, DealCloud
- **Support and Helpdesk**: Zendesk, Intercom, Freshdesk, Front, Pylon, LiveAgent, Plain, Help Scout, Gorgias, Gladly
- **Communications & Messaging**: Slack, Twilio, Zoho Cliq, Lark, Pumble, Discord, Telegram, WhatsApp Business, Aircall, Vonage
- **Marketing, Ads & Social**: Google Ads, Meta Ads, LinkedIn Ads, GoHighLevel, Mailchimp, Klaviyo, systeme.io, Pinterest, Threads, SendGrid
- **Ecommerce**: Shopify, WooCommerce, BigCommerce, Salesforce Commerce Cloud, Magento / Adobe Commerce, Squarespace, Ecwid, Gumroad, Amazon Selling Partner API, Fanbasis
- **Data, SEO & Scraping**: DataForSEO, SE Ranking, Ahrefs, MrScraper, Apify, Firecrawl, Bright Data, Sherlock, Waterfall.io, Clay
- **Developer & Infra Platforms**: GitHub, Vercel, Netlify, Cloudflare, Supabase, Neo4j, Snowflake, MongoDB Atlas, Datadog, Sentry
- **Productivity & Project Mgmt**: Notion, Airtable, Linear, Jira, Asana, Monday.com, ClickUp, Coda, Smartsheet, Harvest
- **Finance & Fintech**: Stripe, Plaid, Binance, Paygent Connect, iPayX, QuickBooks, Xero, Brex, Ramp, PitchBook
- **AI, Research & Media-Native**: NotebookLM, Otter AI, Fathom, Consensus, Reducto, Devin, Higgsfield, Mermaid CLI, YouTube Transcript API, Grain

---

## 🔍 Verification & Accuracy Loop

To eliminate hallucinations and avoid ungrounded metrics, the system implements a formal Human-in-the-Loop (HITL) verification loop on a 20-app stratified sample:

```
First Pass Agent Accuracy:     82.5%
        ↓ (Automated Discrepancy Detection & Rubric Checks)
Post-Validation Accuracy:      92.0%
        ↓ (Ground-Truth Human Documentation Audit)
Final Verified Field Accuracy: 97.0%
```

### Documented Correction Case Studies

1. **Google Ads**: Agent originally flagged access as `self-serve-free` due to public OAuth2 documentation. Corrected to `partner-gated` because Google requires a formal Developer Token application review for production API access.
2. **NotebookLM**: Agent initially rated buildability as `easy` by conflating it with the Google Gemini API. Corrected to `blocked` because NotebookLM has zero public standalone developer API endpoints.
3. **Plain**: Agent marked MCP status as `community`. Corrected to `official` upon verifying repository provenance under `github.com/team-plain/plain-mcp`.
4. **Salesforce**: Explicitly updated blocker notes to document Connected App setup and permission set provisioning required for headless agent bots.

---

## 📐 Opportunity Scoring Rubric (10 Points)

The research-derived Opportunity Score evaluates how quickly an engineering team can build a reliable agent tool:

$$\text{Opportunity Score} = \text{API Breadth (0–3)} + \text{Access Simplicity (0–3)} + \text{Docs Quality (0–2)} + \text{MCP (0–1)} + \text{Auth (0–1)}$$

- **API Breadth (0–3)**: Broad CRUD/Graph (3), Medium (2), Narrow (1), Unknown (0)
- **Access Simplicity (0–3)**: Self-serve free (3), Trial/Paid self-checkout (2), Admin approval / Sales (1), Enterprise/Partner-only (0)
- **Documentation Quality (0–2)**: Interactive OpenAPI / code samples (2), Standard reference (1), Poor/Absent (0)
- **MCP Availability (0–1)**: Official or active community MCP server (1), None (0)
- **Authentication Simplicity (0–1)**: Standard API Key / Personal Access Token / Bearer (1), Complex enterprise signature/SAML (0)

### Tiers
- **8–10 Points (Easy Win)**: Immediate build candidates (e.g. GitHub, Supabase, Stripe, Firecrawl, Linear, Twilio).
- **5–7 Points (Evaluate)**: Viable tools with minor OAuth/rate limit overhead (e.g. Slack, Notion, Zendesk, HubSpot).
- **0–4 Points (Outreach / Gated)**: Enterprise contracts or partner access required (e.g. Google Ads, Amazon SP-API, DealCloud, PitchBook).

---

## 🚀 Quickstart & Setup

### 1. Prerequisites
- Python 3.11 or higher

### 2. Installation
```bash
# Clone repository
git clone https://github.com/YOUR_USERNAME/app-research-agent.git
cd app-research-agent

# Install dependencies
pip install -r requirements.txt
```

### 3. Running the Master Pipeline
```bash
python scripts/run_full_pipeline.py
```

### 4. Running Individual Pipeline Steps
```bash
# Step 1: Run research on full catalog or specific app
python scripts/run_research.py --category "CRM and Sales"

# Step 2: Run automated validation & adversarial audit
python scripts/run_validation.py

# Step 3: Run statistics, opportunity scoring, and clustering
python scripts/run_analysis.py

# Compile HTML Case Study
python scripts/compile_case_study.py
```

### 5. Running the Test Suite
```bash
pytest -v tests/
```

### 6. Viewing Outputs
- **Recruiter Case Study**: Open `output/case-study.html` directly in any web browser (no local server or npm build required).
- **Interactive Web App**: Start `python -m http.server 8000` and visit `http://localhost:8000/web/index.html` to run live research queries and access the human verification audit console.

---

## 🔒 Security & Zero Fabrication Policy

- **No Secrets Committed**: All environment variables use `.env.example` templates and are excluded via `.gitignore`.
- **Zero Hallucination / Fabrication**: No endpoints, authentication schemes, or accuracy numbers are invented. If an API is inaccessible or missing, it is explicitly classified as `unavailable` or `blocked` with supporting evidence.
- **Offline Self-Contained Deliverable**: `output/case-study.html` is 100% self-contained with embedded CSS design tokens and SVG charts to guarantee perfect rendering in air-gapped or offline recruiter evaluation environments.

---

## 📄 License
MIT License. Developed as an evidence-first AI Product Operations research project.
