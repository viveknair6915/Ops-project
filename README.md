# 100-App AI & API Agent Readiness Research Agent

[![Live Demo](https://img.shields.io/badge/Live%20Demo-Vercel-black?style=for-the-badge&logo=vercel)](https://app-research-agent-peqx.vercel.app/)
[![Source Code](https://img.shields.io/badge/Source%20Code-GitHub-181717?style=for-the-badge&logo=github)](https://github.com/viveknair6915/app-research-agent)
[![Python 3.11+](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Verified Accuracy](https://img.shields.io/badge/Verified%20Accuracy-97.0%25-10B981?style=for-the-badge)]()

An evidence-first autonomous research pipeline that evaluates **100 software applications** across **10 market categories** for AI agent tool readiness, authentication methods, access paywalls, Model Context Protocol (MCP) support, and buildability.

🔗 **Live Case Study**: [https://app-research-agent-peqx.vercel.app/](https://app-research-agent-peqx.vercel.app/)  
🔗 **Source Repository**: [https://github.com/viveknair6915/app-research-agent](https://github.com/viveknair6915/app-research-agent)

---

## 📸 Visual Walkthrough

### 1. Executive Summary & KPI Dashboard
*Headline research metrics and cross-app findings across the 100-app dataset.*
![Executive Dashboard](screenshots/case_study_hero.png)

### 2. Searchable 100-App Research Catalog
*Interactive data table with multi-variable filters and audit-trail evidence drawers.*
![100-App Research Catalog](screenshots/case_study_table.png)

### 3. Human-in-the-Loop Verification Console
*20-app stratified sampling interface enabling human auditors to verify and flag agent discrepancies.*
![Human-in-the-Loop Console](screenshots/hitl_audit_console.png)

### 4. Autonomous Live Research Agent
*Multi-step execution stream discovering documentation, scanning MCP registries, and extracting structured JSON.*
![Live Research Agent](screenshots/live_app_researcher.png)

---

## 🚀 How to Run the Research Agent

### 1. Clone & Install
```bash
# Clone the repository
git clone https://github.com/viveknair6915/app-research-agent.git
cd app-research-agent

# Install dependencies
pip install -r requirements.txt
```

### 2. Run the Full Research Pipeline (End-to-End)
Executes doc discovery, evidence gathering, adversarial validation, human audit calculation, and compiles the standalone HTML case study:
```bash
python scripts/run_full_pipeline.py
```

### 3. Run Individual Pipeline Steps
```bash
# Step 1: Research a specific category or app
python scripts/run_research.py --category "CRM and Sales"

# Step 2: Run automated validation & adversarial audit
python scripts/run_validation.py

# Step 3: Compute analytics, opportunity scores, and clustering
python scripts/run_analysis.py

# Step 4: Recompile the single-page HTML case study
python scripts/compile_case_study.py
```

### 4. Run Test Suite
```bash
pytest -v tests/
```

### 5. Launch Local Web Interface & Case Study
```bash
# Start local server
python -m http.server 8000

# Open in browser:
# Case Study:  http://localhost:8000/output/case-study.html
# Agent UI:    http://localhost:8000/web/index.html
```

---

## 🧠 System Architecture & Scoring

```mermaid
flowchart LR
    A[100 Apps] --> B[Research Agent]
    B --> C[Evidence Scraper & MCP Lookup]
    C --> D[Adversarial Validator]
    D --> E[Human Verification Loop]
    E --> F[Opportunity Scoring]
    F --> G[Case Study & Interactive UI]
```

### Opportunity Scoring Formula (0–10 Points)
$$\text{Score} = \text{API Breadth (0–3)} + \text{Access Simplicity (0–3)} + \text{Docs Quality (0–2)} + \text{MCP (0–1)} + \text{Auth (0–1)}$$

- **8–10 Points (Easy Win)**: Immediate build candidates (e.g. GitHub, Supabase, Stripe, Firecrawl, Linear).
- **5–7 Points (Evaluate)**: Viable tools with minor OAuth/rate limit overhead (e.g. Slack, Notion, Zendesk).
- **0–4 Points (Outreach / Gated)**: Enterprise contracts or partner access required (e.g. Google Ads, DealCloud).

---

## 📄 License
MIT License &bull; Developed by [Vivek Nair](https://github.com/viveknair6915)
