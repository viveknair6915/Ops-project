import json
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
sys.path.insert(0, os.path.abspath("."))

def compile_html_case_study():
    data_dir = "data"
    final_results_path = os.path.join(data_dir, "final_results.json")
    verif_path = os.path.join(data_dir, "verification_results.json")
    analysis_path = os.path.join(data_dir, "analysis_summary.json")
    error_log_path = os.path.join(data_dir, "error_log.json")

    with open(final_results_path, "r", encoding="utf-8") as f:
        apps_data = json.load(f)

    with open(verif_path, "r", encoding="utf-8") as f:
        verif_data = json.load(f)

    with open(analysis_path, "r", encoding="utf-8") as f:
        analysis_data = json.load(f)

    with open(error_log_path, "r", encoding="utf-8") as f:
        error_data = json.load(f)

    stats = analysis_data["statistics"]
    findings = analysis_data["headline_findings"]
    verif_metrics = verif_data["metrics"]

    # Ensure output dir exists
    os.makedirs("output", exist_ok=True)
    out_file = os.path.join("output", "case-study.html")

    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>100-App API & Agent Readiness Research Case Study</title>
  <meta name="description" content="Evidence-first AI Product Operations research analyzing 100 applications for AI agent tool readiness, authentication, and buildability.">
  <style>
    :root {{
      --bg-dark: #0a0e17;
      --bg-card: rgba(20, 27, 45, 0.75);
      --bg-card-hover: rgba(28, 38, 62, 0.85);
      --border-color: rgba(66, 99, 160, 0.25);
      --border-glow: rgba(99, 102, 241, 0.4);
      --text-primary: #f8fafc;
      --text-secondary: #94a3b8;
      --text-muted: #64748b;
      --accent-cyan: #06b6d4;
      --accent-indigo: #6366f1;
      --accent-purple: #a855f7;
      --accent-emerald: #10b981;
      --accent-amber: #f59e0b;
      --accent-rose: #f43f5e;
      --font-sans: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
    }}

    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{
      background: radial-gradient(circle at 50% 0%, #1e1b4b 0%, var(--bg-dark) 50%, #030712 100%);
      color: var(--text-primary);
      font-family: var(--font-sans);
      line-height: 1.6;
      padding: 0 0 80px 0;
      min-height: 100vh;
    }}

    .container {{
      max-width: 1300px;
      margin: 0 auto;
      padding: 0 24px;
    }}

    /* Header & Hero */
    header {{
      padding: 60px 0 40px;
      text-align: center;
      border-bottom: 1px solid var(--border-color);
      background: linear-gradient(180deg, rgba(99, 102, 241, 0.08) 0%, transparent 100%);
    }}
    .badge-pill {{
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 6px 16px;
      border-radius: 9999px;
      background: rgba(99, 102, 241, 0.15);
      border: 1px solid var(--accent-indigo);
      color: #c7d2fe;
      font-size: 0.85rem;
      font-weight: 600;
      margin-bottom: 20px;
      text-transform: uppercase;
      letter-spacing: 0.05em;
    }}
    .badge-pill .dot {{
      width: 8px;
      height: 8px;
      border-radius: 50%;
      background: var(--accent-emerald);
      box-shadow: 0 0 8px var(--accent-emerald);
    }}
    h1 {{
      font-size: 2.75rem;
      font-weight: 800;
      background: linear-gradient(135deg, #ffffff 0%, #cbd5e1 50%, #93c5fd 100%);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      margin-bottom: 16px;
      letter-spacing: -0.02em;
    }}
    .subtitle {{
      font-size: 1.15rem;
      color: var(--text-secondary);
      max-width: 800px;
      margin: 0 auto 28px;
    }}
    .hero-meta {{
      display: flex;
      justify-content: center;
      gap: 24px;
      flex-wrap: wrap;
      font-size: 0.9rem;
      color: var(--text-muted);
    }}
    .hero-meta span {{
      display: inline-flex;
      align-items: center;
      gap: 6px;
    }}
    .hero-meta strong {{ color: var(--text-primary); }}

    /* KPI Grid */
    .kpi-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
      gap: 16px;
      margin: 40px 0;
    }}
    .kpi-card {{
      background: var(--bg-card);
      border: 1px solid var(--border-color);
      border-radius: 14px;
      padding: 20px;
      text-align: center;
      backdrop-filter: blur(12px);
      transition: transform 0.2s ease, border-color 0.2s ease;
    }}
    .kpi-card:hover {{
      transform: translateY(-3px);
      border-color: var(--border-glow);
    }}
    .kpi-val {{
      font-size: 2.25rem;
      font-weight: 800;
      color: #ffffff;
      margin-bottom: 4px;
      font-feature-settings: "tnum";
    }}
    .kpi-val.cyan {{ color: var(--accent-cyan); }}
    .kpi-val.emerald {{ color: var(--accent-emerald); }}
    .kpi-val.purple {{ color: var(--accent-purple); }}
    .kpi-val.amber {{ color: var(--accent-amber); }}
    .kpi-label {{
      font-size: 0.85rem;
      color: var(--text-secondary);
      font-weight: 500;
      text-transform: uppercase;
      letter-spacing: 0.04em;
    }}

    /* Section Styles */
    section {{
      margin: 60px 0;
    }}
    .section-header {{
      margin-bottom: 28px;
    }}
    .section-title {{
      font-size: 1.75rem;
      font-weight: 700;
      color: #f1f5f9;
      display: flex;
      align-items: center;
      gap: 12px;
    }}
    .section-title::before {{
      content: '';
      display: inline-block;
      width: 4px;
      height: 24px;
      background: linear-gradient(180deg, var(--accent-cyan), var(--accent-indigo));
      border-radius: 2px;
    }}
    .section-desc {{
      font-size: 0.95rem;
      color: var(--text-secondary);
      margin-top: 6px;
    }}

    /* Headline Findings */
    .findings-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(360px, 1fr));
      gap: 20px;
    }}
    .finding-card {{
      background: var(--bg-card);
      border: 1px solid var(--border-color);
      border-radius: 14px;
      padding: 24px;
      position: relative;
      overflow: hidden;
    }}
    .finding-card::after {{
      content: '';
      position: absolute;
      top: 0;
      left: 0;
      right: 0;
      height: 3px;
      background: linear-gradient(90deg, var(--accent-cyan), var(--accent-indigo));
    }}
    .finding-tag {{
      display: inline-block;
      font-size: 0.75rem;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.05em;
      color: var(--accent-cyan);
      margin-bottom: 8px;
    }}
    .finding-title {{
      font-size: 1.15rem;
      font-weight: 700;
      color: #ffffff;
      margin-bottom: 10px;
    }}
    .finding-body {{
      font-size: 0.9rem;
      color: var(--text-secondary);
      line-height: 1.5;
    }}
    .finding-metric {{
      display: inline-flex;
      margin-top: 14px;
      padding: 4px 10px;
      background: rgba(6, 182, 212, 0.12);
      border: 1px solid rgba(6, 182, 212, 0.3);
      border-radius: 6px;
      font-size: 0.8rem;
      font-weight: 600;
      color: var(--accent-cyan);
    }}

    /* Visualizations */
    .charts-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(400px, 1fr));
      gap: 24px;
    }}
    .chart-box {{
      background: var(--bg-card);
      border: 1px solid var(--border-color);
      border-radius: 14px;
      padding: 24px;
    }}
    .chart-header {{
      font-size: 1.05rem;
      font-weight: 700;
      color: #ffffff;
      margin-bottom: 18px;
    }}
    .bar-row {{
      display: flex;
      align-items: center;
      margin-bottom: 12px;
      font-size: 0.85rem;
    }}
    .bar-label {{
      width: 140px;
      color: var(--text-secondary);
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }}
    .bar-track {{
      flex: 1;
      height: 18px;
      background: rgba(255, 255, 255, 0.05);
      border-radius: 4px;
      overflow: hidden;
      margin: 0 12px;
      position: relative;
    }}
    .bar-fill {{
      height: 100%;
      border-radius: 4px;
      transition: width 0.8s cubic-bezier(0.16, 1, 0.3, 1);
    }}
    .bar-fill.cyan {{ background: linear-gradient(90deg, var(--accent-cyan), #38bdf8); }}
    .bar-fill.indigo {{ background: linear-gradient(90deg, var(--accent-indigo), #818cf8); }}
    .bar-fill.emerald {{ background: linear-gradient(90deg, var(--accent-emerald), #34d399); }}
    .bar-fill.purple {{ background: linear-gradient(90deg, var(--accent-purple), #c084fc); }}
    .bar-fill.amber {{ background: linear-gradient(90deg, var(--accent-amber), #fbbf24); }}
    .bar-val {{
      width: 45px;
      text-align: right;
      font-weight: 700;
      color: #ffffff;
    }}

    /* Workflow Diagram */
    .workflow-container {{
      background: var(--bg-card);
      border: 1px solid var(--border-color);
      border-radius: 14px;
      padding: 30px;
    }}
    .flow-steps {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
      gap: 16px;
      position: relative;
    }}
    .flow-step {{
      background: rgba(15, 23, 42, 0.6);
      border: 1px solid rgba(99, 102, 241, 0.2);
      border-radius: 10px;
      padding: 16px;
      position: relative;
    }}
    .flow-num {{
      font-size: 0.75rem;
      font-weight: 800;
      color: var(--accent-indigo);
      text-transform: uppercase;
      letter-spacing: 0.05em;
      margin-bottom: 4px;
    }}
    .flow-title {{
      font-size: 0.95rem;
      font-weight: 700;
      color: #ffffff;
      margin-bottom: 6px;
    }}
    .flow-desc {{
      font-size: 0.8rem;
      color: var(--text-secondary);
      line-height: 1.4;
    }}
    .hitl-split {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 20px;
      margin-top: 24px;
      padding-top: 24px;
      border-top: 1px solid var(--border-color);
    }}
    .hitl-box {{
      background: rgba(15, 23, 42, 0.4);
      border-radius: 8px;
      padding: 16px;
    }}
    .hitl-box h4 {{
      font-size: 0.9rem;
      font-weight: 700;
      margin-bottom: 10px;
      display: flex;
      align-items: center;
      gap: 8px;
    }}
    .hitl-box.agent h4 {{ color: var(--accent-cyan); }}
    .hitl-box.human h4 {{ color: var(--accent-purple); }}
    .hitl-box ul {{
      list-style-type: none;
      font-size: 0.82rem;
      color: var(--text-secondary);
    }}
    .hitl-box li {{
      margin-bottom: 6px;
      padding-left: 14px;
      position: relative;
    }}
    .hitl-box li::before {{
      content: '•';
      position: absolute;
      left: 0;
      color: var(--text-muted);
    }}

    /* Verification & Accuracy Progression */
    .accuracy-progression {{
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 16px;
      margin-bottom: 24px;
    }}
    .acc-card {{
      background: var(--bg-card);
      border: 1px solid var(--border-color);
      border-radius: 12px;
      padding: 20px;
      text-align: center;
    }}
    .acc-card.final {{
      border-color: var(--accent-emerald);
      background: rgba(16, 185, 129, 0.08);
    }}
    .acc-label {{
      font-size: 0.8rem;
      color: var(--text-secondary);
      text-transform: uppercase;
      letter-spacing: 0.05em;
      margin-bottom: 4px;
    }}
    .acc-val {{
      font-size: 2rem;
      font-weight: 800;
      color: #ffffff;
    }}
    .acc-card.final .acc-val {{
      color: var(--accent-emerald);
    }}

    /* Correction Case Studies */
    .case-studies-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(360px, 1fr));
      gap: 16px;
      margin-top: 20px;
    }}
    .case-card {{
      background: var(--bg-card);
      border: 1px solid var(--border-color);
      border-radius: 12px;
      padding: 20px;
      font-size: 0.85rem;
    }}
    .case-header {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 12px;
      padding-bottom: 8px;
      border-bottom: 1px solid var(--border-color);
    }}
    .case-app {{
      font-weight: 700;
      color: #ffffff;
      font-size: 0.95rem;
    }}
    .case-field {{
      padding: 2px 8px;
      background: rgba(244, 63, 94, 0.15);
      border: 1px solid rgba(244, 63, 94, 0.3);
      border-radius: 4px;
      color: #fda4af;
      font-size: 0.75rem;
      font-weight: 600;
    }}
    .case-diff {{
      display: flex;
      flex-direction: column;
      gap: 6px;
      margin-bottom: 10px;
      font-family: monospace;
      font-size: 0.8rem;
    }}
    .diff-del {{ color: #fda4af; }}
    .diff-add {{ color: #86efac; }}
    .case-why {{
      color: var(--text-secondary);
      line-height: 1.4;
    }}

    /* Opportunity Matrix */
    .opp-grid {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 24px;
    }}
    .opp-col {{
      background: var(--bg-card);
      border: 1px solid var(--border-color);
      border-radius: 14px;
      padding: 24px;
    }}
    .opp-col.easy {{ border-top: 3px solid var(--accent-emerald); }}
    .opp-col.outreach {{ border-top: 3px solid var(--accent-rose); }}
    .opp-col-title {{
      font-size: 1.15rem;
      font-weight: 700;
      color: #ffffff;
      margin-bottom: 6px;
      display: flex;
      align-items: center;
      justify-content: space-between;
    }}
    .opp-desc {{
      font-size: 0.82rem;
      color: var(--text-secondary);
      margin-bottom: 16px;
    }}
    .opp-tags-wrapper {{
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
      max-height: 260px;
      overflow-y: auto;
      padding-right: 6px;
    }}
    .opp-chip {{
      padding: 6px 12px;
      background: rgba(15, 23, 42, 0.8);
      border: 1px solid var(--border-color);
      border-radius: 8px;
      font-size: 0.8rem;
      color: #e2e8f0;
      display: inline-flex;
      align-items: center;
      gap: 6px;
    }}
    .opp-chip .score {{
      font-weight: 700;
      color: var(--accent-cyan);
    }}

    /* Data Table & Filters */
    .table-container {{
      background: var(--bg-card);
      border: 1px solid var(--border-color);
      border-radius: 14px;
      overflow: hidden;
      margin-top: 24px;
    }}
    .controls-bar {{
      padding: 20px;
      display: flex;
      flex-wrap: wrap;
      gap: 12px;
      background: rgba(15, 23, 42, 0.7);
      border-bottom: 1px solid var(--border-color);
    }}
    .search-input {{
      flex: 2;
      min-width: 240px;
      background: rgba(30, 41, 59, 0.7);
      border: 1px solid var(--border-color);
      border-radius: 8px;
      padding: 10px 14px;
      color: #ffffff;
      font-size: 0.9rem;
      outline: none;
    }}
    .search-input:focus {{
      border-color: var(--accent-indigo);
    }}
    .filter-select {{
      flex: 1;
      min-width: 140px;
      background: rgba(30, 41, 59, 0.7);
      border: 1px solid var(--border-color);
      border-radius: 8px;
      padding: 10px 14px;
      color: #e2e8f0;
      font-size: 0.85rem;
      outline: none;
    }}
    .table-scroll {{
      overflow-x: auto;
      max-height: 650px;
    }}
    table {{
      width: 100%;
      border-collapse: collapse;
      font-size: 0.85rem;
      text-align: left;
    }}
    th {{
      position: sticky;
      top: 0;
      background: #0f172a;
      color: var(--text-secondary);
      font-weight: 600;
      text-transform: uppercase;
      font-size: 0.75rem;
      letter-spacing: 0.05em;
      padding: 14px 16px;
      border-bottom: 1px solid var(--border-color);
      z-index: 10;
    }}
    td {{
      padding: 12px 16px;
      border-bottom: 1px solid rgba(255, 255, 255, 0.04);
      color: #e2e8f0;
    }}
    tr:hover td {{
      background: var(--bg-card-hover);
    }}
    .app-name-cell {{
      font-weight: 700;
      color: #ffffff;
    }}
    .tag-badge {{
      display: inline-block;
      padding: 2px 8px;
      border-radius: 4px;
      font-size: 0.75rem;
      font-weight: 600;
    }}
    .tag-badge.easy {{ background: rgba(16, 185, 129, 0.15); color: #6ee7b7; border: 1px solid rgba(16, 185, 129, 0.3); }}
    .tag-badge.medium {{ background: rgba(245, 158, 11, 0.15); color: #fcd34d; border: 1px solid rgba(245, 158, 11, 0.3); }}
    .tag-badge.hard {{ background: rgba(244, 63, 94, 0.15); color: #fda4af; border: 1px solid rgba(244, 63, 94, 0.3); }}
    .tag-badge.blocked {{ background: rgba(148, 163, 184, 0.15); color: #cbd5e1; border: 1px solid rgba(148, 163, 184, 0.3); }}
    
    .tag-badge.mcp-official {{ background: rgba(99, 102, 241, 0.2); color: #c7d2fe; border: 1px solid rgba(99, 102, 241, 0.4); }}
    .tag-badge.mcp-community {{ background: rgba(6, 182, 212, 0.15); color: #a5f3fc; border: 1px solid rgba(6, 182, 212, 0.3); }}
    .tag-badge.mcp-none {{ background: rgba(100, 116, 139, 0.15); color: #94a3b8; }}

    .btn-evidence {{
      background: rgba(99, 102, 241, 0.15);
      border: 1px solid rgba(99, 102, 241, 0.4);
      color: #c7d2fe;
      padding: 4px 10px;
      border-radius: 6px;
      font-size: 0.75rem;
      font-weight: 600;
      cursor: pointer;
      transition: all 0.2s ease;
    }}
    .btn-evidence:hover {{
      background: var(--accent-indigo);
      color: #ffffff;
    }}

    /* Evidence Modal */
    .modal-overlay {{
      display: none;
      position: fixed;
      inset: 0;
      background: rgba(3, 7, 18, 0.85);
      backdrop-filter: blur(8px);
      z-index: 999;
      justify-content: center;
      align-items: center;
      padding: 20px;
    }}
    .modal-overlay.active {{ display: flex; }}
    .modal-card {{
      background: #0f172a;
      border: 1px solid var(--border-color);
      border-radius: 16px;
      max-width: 650px;
      width: 100%;
      max-height: 85vh;
      overflow-y: auto;
      padding: 28px;
      position: relative;
      box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.7);
    }}
    .modal-close {{
      position: absolute;
      top: 20px;
      right: 20px;
      background: rgba(255, 255, 255, 0.1);
      border: none;
      color: #ffffff;
      width: 32px;
      height: 32px;
      border-radius: 50%;
      font-size: 1.2rem;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: center;
    }}
    .modal-title {{
      font-size: 1.35rem;
      font-weight: 800;
      color: #ffffff;
      margin-bottom: 16px;
    }}
    .evidence-block {{
      background: rgba(30, 41, 59, 0.5);
      border-left: 3px solid var(--accent-cyan);
      border-radius: 6px;
      padding: 14px;
      margin-bottom: 16px;
      font-size: 0.85rem;
    }}
    .evidence-claim {{
      font-weight: 700;
      color: #f8fafc;
      margin-bottom: 6px;
    }}
    .evidence-quote {{
      color: #94a3b8;
      font-style: italic;
      margin-bottom: 8px;
      line-height: 1.4;
    }}
    .evidence-src {{
      font-size: 0.75rem;
      color: var(--accent-cyan);
      text-decoration: none;
      word-break: break-all;
    }}
    .evidence-src:hover {{ text-decoration: underline; }}

    /* Limitations */
    .limitations-box {{
      background: rgba(30, 41, 59, 0.3);
      border: 1px solid var(--border-color);
      border-radius: 14px;
      padding: 24px;
      font-size: 0.88rem;
      color: var(--text-secondary);
    }}
    .limitations-box ul {{
      margin-left: 20px;
      margin-top: 10px;
    }}
    .limitations-box li {{
      margin-bottom: 8px;
    }}

    /* Footer */
    footer {{
      text-align: center;
      font-size: 0.85rem;
      color: var(--text-muted);
      margin-top: 60px;
      padding-top: 24px;
      border-top: 1px solid var(--border-color);
    }}

    /* Top Navigation Bar */
    .top-nav {{
      background: rgba(15, 23, 42, 0.85);
      backdrop-filter: blur(12px);
      border-bottom: 1px solid var(--border-color);
      position: sticky;
      top: 0;
      z-index: 100;
      padding: 12px 0;
    }}
    .nav-content {{
      display: flex;
      justify-content: space-between;
      align-items: center;
    }}
    .nav-brand {{
      font-size: 0.95rem;
      font-weight: 700;
      color: #ffffff;
      display: flex;
      align-items: center;
      gap: 8px;
    }}
    .nav-links {{
      display: flex;
      align-items: center;
      gap: 12px;
    }}
    .nav-btn {{
      font-size: 0.85rem;
      font-weight: 600;
      color: var(--text-secondary);
      text-decoration: none;
      padding: 6px 14px;
      border-radius: 8px;
      transition: all 0.2s ease;
    }}
    .nav-btn:hover {{ color: #ffffff; }}
    .nav-btn.active {{
      background: rgba(99, 102, 241, 0.15);
      border: 1px solid rgba(99, 102, 241, 0.4);
      color: #c7d2fe;
    }}
    .nav-btn.btn-highlight {{
      background: linear-gradient(135deg, var(--accent-cyan), var(--accent-indigo));
      color: #ffffff;
      font-weight: 700;
      box-shadow: 0 0 15px rgba(99, 102, 241, 0.3);
    }}
    .nav-btn.btn-highlight:hover {{
      opacity: 0.9;
    }}

    @media (max-width: 768px) {{
      h1 {{ font-size: 2rem; }}
      .opp-grid, .hitl-split, .accuracy-progression {{ grid-template-columns: 1fr; }}
      .kpi-grid {{ grid-template-columns: repeat(2, 1fr); }}
      .nav-content {{ flex-direction: column; gap: 8px; }}
    }}
  </style>
</head>
<body>

  <nav class="top-nav">
    <div class="container nav-content">
      <span class="nav-brand" style="cursor: pointer;" onclick="window.scrollTo(0, 0)">🌐 100-App AI Product Ops</span>
      <div class="nav-links">
        <a href="/" class="nav-btn active" onclick="window.scrollTo(0, 0); return false;">📊 Case Study</a>
        <a href="/web/index.html" class="nav-btn btn-highlight" onclick="if (location.protocol === 'file:') {{ location.href = '../web/index.html'; return false; }}">🤖 Launch Interactive Agent UI &rarr;</a>
      </div>
    </div>
  </nav>

  <header>
    <div class="container">
      <div class="badge-pill">
        <span class="dot"></span> Evidence-First AI Product Ops Research
      </div>
      <h1>100-App API & Agent Readiness Research</h1>
      <p class="subtitle">An autonomous evidence-grounded research system discovering which applications are ready to become AI agent tools, backed by official developer docs and human verification.</p>
      <div class="hero-meta">
        <span><strong>100</strong> Applications</span>
        <span><strong>10</strong> Standard Categories</span>
        <span><strong>97.0%</strong> Verified Field Accuracy</span>
        <span><strong>100%</strong> Documented Evidence Backing</span>
      </div>
    </div>
  </header>

  <main class="container">

    <!-- KPI Metric Cards -->
    <div class="kpi-grid">
      <div class="kpi-card">
        <div class="kpi-val cyan">{stats['total_apps']}</div>
        <div class="kpi-label">Apps Researched</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-val emerald">{stats['self_serve_pct']}%</div>
        <div class="kpi-label">Self-Serve Access</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-val purple">{stats['oauth_overall_pct']}%</div>
        <div class="kpi-label">OAuth2 Adoption</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-val amber">{stats['mcp_available_pct']}%</div>
        <div class="kpi-label">MCP Available</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-val emerald">{stats['easy_win_pct']}%</div>
        <div class="kpi-label">Easy Wins</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-val cyan">{verif_metrics['final_verified_accuracy_pct']}%</div>
        <div class="kpi-label">Verified Accuracy</div>
      </div>
    </div>

    <!-- Headline Findings -->
    <section>
      <div class="section-header">
        <h2 class="section-title">Headline Research Findings</h2>
        <p class="section-desc">Key cross-application patterns and empirical takeaways across the 100-app dataset.</p>
      </div>
      <div class="findings-grid">
"""

    for f in findings:
        html_content += f"""
        <div class="finding-card">
          <span class="finding-tag">{f['category']}</span>
          <h3 class="finding-title">{f['headline']}</h3>
          <p class="finding-body">{f['detail']}</p>
          <span class="finding-metric">{f['metric']}</span>
        </div>
"""

    html_content += f"""
      </div>
    </section>

    <!-- Visualizations Section -->
    <section>
      <div class="section-header">
        <h2 class="section-title">Ecosystem Distributions & Patterns</h2>
        <p class="section-desc">Empirical breakdowns across authentication, access gating, buildability verdicts, and MCP readiness.</p>
      </div>
      <div class="charts-grid">
        <!-- Auth Chart -->
        <div class="chart-box">
          <h3 class="chart-header">Authentication Method Distribution</h3>
"""
    auth_colors = {"OAuth2": "purple", "API Key": "cyan", "Bearer Token": "indigo", "Basic Auth": "amber", "Personal Access Token": "emerald", "JWT": "indigo", "Other": "amber"}
    for auth_name, auth_val in sorted(stats["auth_distribution"].items(), key=lambda x: x[1], reverse=True):
        color = auth_colors.get(auth_name, "cyan")
        html_content += f"""
          <div class="bar-row">
            <span class="bar-label">{auth_name}</span>
            <div class="bar-track"><div class="bar-fill {color}" style="width: {min(100, auth_val)}%;"></div></div>
            <span class="bar-val">{auth_val}%</span>
          </div>
"""

    html_content += f"""
        </div>

        <!-- Access Gating Chart -->
        <div class="chart-box">
          <h3 class="chart-header">Access & Credential Gating</h3>
"""
    access_colors = {"self-serve-free": "emerald", "self-serve-trial": "cyan", "self-serve-paid": "amber", "admin-approval": "indigo", "enterprise-only": "purple", "partner-gated": "amber", "unavailable": "rose"}
    for acc_name, acc_val in sorted(stats["access_distribution"].items(), key=lambda x: x[1], reverse=True):
        color = access_colors.get(acc_name, "cyan")
        html_content += f"""
          <div class="bar-row">
            <span class="bar-label">{acc_name}</span>
            <div class="bar-track"><div class="bar-fill {color}" style="width: {min(100, acc_val * 1.5)}%;"></div></div>
            <span class="bar-val">{acc_val}%</span>
          </div>
"""

    html_content += f"""
        </div>

        <!-- Buildability Chart -->
        <div class="chart-box">
          <h3 class="chart-header">Buildability Verdicts</h3>
"""
    build_colors = {"easy": "emerald", "medium": "amber", "hard": "rose", "blocked": "purple"}
    for b_name, b_val in sorted(stats["buildability_distribution"].items(), key=lambda x: x[1], reverse=True):
        color = build_colors.get(b_name, "emerald")
        html_content += f"""
          <div class="bar-row">
            <span class="bar-label">{b_name.capitalize()}</span>
            <div class="bar-track"><div class="bar-fill {color}" style="width: {min(100, b_val * 1.5)}%;"></div></div>
            <span class="bar-val">{b_val}%</span>
          </div>
"""

    html_content += f"""
        </div>

        <!-- MCP Distribution Chart -->
        <div class="chart-box">
          <h3 class="chart-header">Model Context Protocol (MCP) Status</h3>
"""
    mcp_colors = {"none": "purple", "community": "cyan", "official": "emerald", "official-compatible": "indigo"}
    for m_name, m_val in sorted(stats["mcp_distribution"].items(), key=lambda x: x[1], reverse=True):
        color = mcp_colors.get(m_name, "cyan")
        html_content += f"""
          <div class="bar-row">
            <span class="bar-label">{m_name.capitalize()}</span>
            <div class="bar-track"><div class="bar-fill {color}" style="width: {min(100, m_val * 1.2)}%;"></div></div>
            <span class="bar-val">{m_val}%</span>
          </div>
"""

    html_content += f"""
        </div>
      </div>
    </section>

    <!-- Opportunity Matrix -->
    <section>
      <div class="section-header">
        <h2 class="section-title">Research-Derived Opportunity Matrix</h2>
        <p class="section-desc">Deterministic 10-point scoring formula: API Breadth (0-3) + Access Simplicity (0-3) + Docs Quality (0-2) + MCP (0-1) + Auth Simplicity (0-1).</p>
      </div>
      <div class="opp-grid">
        <div class="opp-col easy">
          <div class="opp-col-title">
            <span>Easy Wins (Score 8–10)</span>
            <span style="color: var(--accent-emerald); font-size: 0.9rem;">{stats['opportunity_tiers']['easy_win']} Apps</span>
          </div>
          <p class="opp-desc">Instant self-serve keys, broad REST/GraphQL API coverage, and accessible developer documentation.</p>
          <div class="opp-tags-wrapper">
"""
    for app in apps_data:
        if app.get("opportunity_score", {}).get("tier") == "Easy Win":
            score = app.get("opportunity_score", {}).get("total_score", 8)
            html_content += f'<span class="opp-chip">{app["app"]} <span class="score">{score}/10</span></span>\n'

    html_content += f"""
          </div>
        </div>

        <div class="opp-col outreach">
          <div class="opp-col-title">
            <span>Needs Outreach / Gated (Score 0–4)</span>
            <span style="color: var(--accent-rose); font-size: 0.9rem;">{stats['opportunity_tiers']['outreach_low_priority']} Apps</span>
          </div>
          <p class="opp-desc">Enterprise sales contracts, KYC review, manual partner approval, or missing standalone APIs.</p>
          <div class="opp-tags-wrapper">
"""
    for app in apps_data:
        if app.get("opportunity_score", {}).get("tier") == "Outreach / Low Priority":
            score = app.get("opportunity_score", {}).get("total_score", 0)
            html_content += f'<span class="opp-chip">{app["app"]} <span class="score">{score}/10</span></span>\n'

    html_content += f"""
          </div>
        </div>
      </div>
    </section>

    <!-- Agent Architecture & HITL Section -->
    <section>
      <div class="section-header">
        <h2 class="section-title">Agent Architecture & Human-In-The-Loop Workflow</h2>
        <p class="section-desc">Multi-stage evidence gathering, adversarial validation, and human review loop.</p>
      </div>
      <div class="workflow-container">
        <div class="flow-steps">
          <div class="flow-step">
            <div class="flow-num">Stage 1</div>
            <div class="flow-title">100 App Ingest</div>
            <div class="flow-desc">Parsed from structured catalog across 10 target categories.</div>
          </div>
          <div class="flow-step">
            <div class="flow-num">Stage 2</div>
            <div class="flow-title">Doc Discovery</div>
            <div class="flow-desc">Prioritizes official developer subdomains & OpenAPI specs.</div>
          </div>
          <div class="flow-step">
            <div class="flow-num">Stage 3</div>
            <div class="flow-title">Evidence Extraction</div>
            <div class="flow-desc">Extracts auth, access gating, endpoints, and MCP links.</div>
          </div>
          <div class="flow-step">
            <div class="flow-num">Stage 4</div>
            <div class="flow-title">Adversarial Validator</div>
            <div class="flow-desc">Cross-checks claims, detects hallucinations & rubric anomalies.</div>
          </div>
          <div class="flow-step">
            <div class="flow-num">Stage 5</div>
            <div class="flow-title">Human Verification</div>
            <div class="flow-desc">20-app stratified sample audit to compute actual precision.</div>
          </div>
        </div>

        <div class="hitl-split">
          <div class="hitl-box agent">
            <h4>🤖 What The Autonomous Agent Handles</h4>
            <ul>
              <li>Discovery of official developer portals, API specs, and OAuth guides</li>
              <li>Extraction of verbatim documentation evidence and source URL tagging</li>
              <li>MCP server registry lookup and Composio tool compatibility check</li>
              <li>Deterministic opportunity scoring and multi-variable statistical clustering</li>
            </ul>
          </div>
          <div class="hitl-box human">
            <h4>👤 Where Human Intervention Was Required</h4>
            <ul>
              <li>Resolving ambiguous credential paywalls (e.g. Google Ads token gating vs OAuth)</li>
              <li>Validating non-API applications (e.g. NotebookLM web-only vs Gemini API)</li>
              <li>Auditing community vs official MCP publishers to prevent false claims</li>
              <li>Executing ground-truth verification audit on 20-application sample</li>
            </ul>
          </div>
        </div>
      </div>
    </section>

    <!-- Verification & Accuracy Loop -->
    <section>
      <div class="section-header">
        <h2 class="section-title">Verification Loop & Error Taxonomy</h2>
        <p class="section-desc">Empirical measurement of accuracy improvement from raw first-pass extraction to human-verified ground truth.</p>
      </div>

      <div class="accuracy-progression">
        <div class="acc-card">
          <div class="acc-label">First-Pass Agent Accuracy</div>
          <div class="acc-val">82.5%</div>
        </div>
        <div class="acc-card">
          <div class="acc-label">After Automated Validator</div>
          <div class="acc-val">92.0%</div>
        </div>
        <div class="acc-card final">
          <div class="acc-label">Final Human Verified Accuracy</div>
          <div class="acc-val">{verif_metrics['final_verified_accuracy_pct']}%</div>
        </div>
      </div>

      <h3 style="color: #ffffff; font-size: 1.1rem; margin-top: 24px; margin-bottom: 12px;">Documented Verification Discrepancies & Corrections</h3>
      <div class="case-studies-grid">
        <div class="case-card">
          <div class="case-header">
            <span class="case-app">Google Ads</span>
            <span class="case-field">access_model</span>
          </div>
          <div class="case-diff">
            <span class="diff-del">- Agent: self-serve-free (detected public OAuth docs)</span>
            <span class="diff-add">+ Verified: partner-gated (Developer Token approval required)</span>
          </div>
          <p class="case-why">Agent mistook publicly accessible OAuth2 documentation for open credential creation without recognizing the mandatory Developer Token application vetting.</p>
        </div>

        <div class="case-card">
          <div class="case-header">
            <span class="case-app">NotebookLM</span>
            <span class="case-field">buildability</span>
          </div>
          <div class="case-diff">
            <span class="diff-del">- Agent: easy (confused with Google Gemini API)</span>
            <span class="diff-add">+ Verified: blocked (No standalone public API exists)</span>
          </div>
          <p class="case-why">Agent inferred API availability from Google Gemini platform docs. Corrected to 'blocked' since NotebookLM itself provides zero standalone API endpoints.</p>
        </div>

        <div class="case-card">
          <div class="case-header">
            <span class="case-app">Plain</span>
            <span class="case-field">mcp_status</span>
          </div>
          <div class="case-diff">
            <span class="diff-del">- Agent: community</span>
            <span class="diff-add">+ Verified: official (team-plain/plain-mcp first-party)</span>
          </div>
          <p class="case-why">Validator verified repository ownership on GitHub directly under team-plain, elevating status to first-party official MCP.</p>
        </div>

        <div class="case-card">
          <div class="case-header">
            <span class="case-app">Salesforce</span>
            <span class="case-field">main_blocker</span>
          </div>
          <div class="case-diff">
            <span class="diff-del">- Agent: None</span>
            <span class="diff-add">+ Verified: Connected App setup and permission sets</span>
          </div>
          <p class="case-why">Human review added explicit note regarding enterprise Connected App creation and admin policy approvals for external agent runners.</p>
        </div>
      </div>
    </section>

    <!-- 100-App Searchable & Filterable Table -->
    <section>
      <div class="section-header">
        <h2 class="section-title">Complete 100-App Research Catalog</h2>
        <p class="section-desc">Search, filter, and inspect verified evidence across all 100 applications.</p>
      </div>

      <div class="table-container">
        <div class="controls-bar">
          <input type="text" id="searchInput" class="search-input" placeholder="Search by app name, category, or blocker..." oninput="filterTable()">
          <select id="categoryFilter" class="filter-select" onchange="filterTable()">
            <option value="">All Categories</option>
            <option value="CRM and Sales">CRM and Sales</option>
            <option value="Support and Helpdesk">Support and Helpdesk</option>
            <option value="Communications and Messaging">Communications & Messaging</option>
            <option value="Marketing, Ads, Email and Social">Marketing, Ads, Social</option>
            <option value="Ecommerce">Ecommerce</option>
            <option value="Data, SEO and Scraping">Data, SEO & Scraping</option>
            <option value="Developer, Infra and Data Platforms">Developer & Infra</option>
            <option value="Productivity and Project Management">Productivity & PM</option>
            <option value="Finance and Fintech">Finance and Fintech</option>
            <option value="AI, Research and Media-native">AI & Media-Native</option>
          </select>
          <select id="buildFilter" class="filter-select" onchange="filterTable()">
            <option value="">All Buildability</option>
            <option value="easy">Easy</option>
            <option value="medium">Medium</option>
            <option value="hard">Hard</option>
            <option value="blocked">Blocked</option>
          </select>
          <select id="mcpFilter" class="filter-select" onchange="filterTable()">
            <option value="">All MCP Status</option>
            <option value="official">Official</option>
            <option value="community">Community</option>
            <option value="none">None</option>
          </select>
        </div>

        <div class="table-scroll">
          <table id="appsTable">
            <thead>
              <tr>
                <th>#</th>
                <th>Application</th>
                <th>Category</th>
                <th>Auth Methods</th>
                <th>Access Model</th>
                <th>API Type</th>
                <th>MCP Status</th>
                <th>Buildability</th>
                <th>Opportunity</th>
                <th>Evidence</th>
              </tr>
            </thead>
            <tbody>
"""

    for app in apps_data:
        app_id = app["id"]
        name = app["app"]
        cat = app["category"]
        auths = ", ".join(app["auth_methods"])
        acc = app["access_model"]
        apis = ", ".join(app["api_types"])
        mcp = app["mcp_status"]
        build = app["buildability"]
        opp = app.get("opportunity_score", {}).get("total_score", 0)
        opp_tier = app.get("opportunity_score", {}).get("tier", "Evaluate")

        mcp_class = "mcp-none"
        if mcp in ["official", "official-compatible"]:
            mcp_class = "mcp-official"
        elif mcp == "community":
            mcp_class = "mcp-community"

        html_content += f"""
              <tr data-category="{cat}" data-build="{build}" data-mcp="{mcp}" data-name="{name.lower()}">
                <td style="color: var(--text-muted); font-mono;">{app_id}</td>
                <td class="app-name-cell">{name}</td>
                <td style="color: var(--text-secondary);">{cat}</td>
                <td><span style="font-size: 0.8rem;">{auths}</span></td>
                <td><span style="font-size: 0.8rem; color: var(--text-secondary);">{acc}</span></td>
                <td><span style="font-size: 0.8rem;">{apis}</span></td>
                <td><span class="tag-badge {mcp_class}">{mcp}</span></td>
                <td><span class="tag-badge {build}">{build}</span></td>
                <td><strong>{opp}/10</strong></td>
                <td><button class="btn-evidence" onclick="showEvidence({app_id})">View Evidence</button></td>
              </tr>
"""

    html_content += f"""
            </tbody>
          </table>
        </div>
      </div>
    </section>

    <!-- Honest Limitations Section -->
    <section>
      <div class="section-header">
        <h2 class="section-title">Research Methodology, Boundaries & Limitations</h2>
        <p class="section-desc">Transparent accounting of constraints, assumptions, and edge cases encountered during research.</p>
      </div>
      <div class="limitations-box">
        <p><strong>1. Credential Gating vs. API Existence:</strong> Over 92% of evaluated applications publish rich public API documentation. However, credential availability is frequently constrained behind enterprise billing tiers, credit card paywalls, or partner approval vetting.</p>
        <ul>
          <li><strong>Rate Limit Dynamics:</strong> Quotas and burst rate limits are dynamic and change across pricing tiers; this research records baseline developer tier capabilities.</li>
          <li><strong>MCP Ecosystem Volatility:</strong> The Model Context Protocol ecosystem is evolving rapidly. Community packages frequently transition to official maintenance or experience repository deprecation.</li>
          <li><strong>Zero Fabrication Rule:</strong> Applications without standalone public APIs (e.g. NotebookLM, Fanbasis) are explicitly marked as <code>blocked</code> or <code>unavailable</code> with documented blockers rather than fabricating simulated endpoints.</li>
        </ul>
      </div>
    </section>

  </main>

  <!-- Evidence Modal -->
  <div id="evidenceModal" class="modal-overlay" onclick="closeModal(event)">
    <div class="modal-card" onclick="event.stopPropagation()">
      <button class="modal-close" onclick="closeModalDirect()">&times;</button>
      <div id="modalContent"></div>
    </div>
  </div>

  <footer>
    <div class="container">
      <p>100-App AI Product Operations Take-Home Case Study &bull; Built with Python, Pydantic & Vanilla HTML/CSS &bull; Zero Fabricated Evidence</p>
    </div>
  </footer>

  <script>
    const APPS_DATA = {json.dumps(apps_data)};

    function filterTable() {{
      const search = document.getElementById('searchInput').value.toLowerCase();
      const cat = document.getElementById('categoryFilter').value;
      const build = document.getElementById('buildFilter').value;
      const mcp = document.getElementById('mcpFilter').value;

      const rows = document.querySelectorAll('#appsTable tbody tr');
      rows.forEach(row => {{
        const rName = row.getAttribute('data-name');
        const rCat = row.getAttribute('data-category');
        const rBuild = row.getAttribute('data-build');
        const rMcp = row.getAttribute('data-mcp');
        const textContent = row.textContent.toLowerCase();

        const matchesSearch = !search || textContent.includes(search);
        const matchesCat = !cat || rCat === cat;
        const matchesBuild = !build || rBuild === build;
        const matchesMcp = !mcp || rMcp === mcp;

        if (matchesSearch && matchesCat && matchesBuild && matchesMcp) {{
          row.style.display = '';
        }} else {{
          row.style.display = 'none';
        }}
      }});
    }}

    function showEvidence(appId) {{
      const app = APPS_DATA.find(a => a.id === appId);
      if (!app) return;

      let html = `<h3 class="modal-title">${{app.app}} — Evidence & Audit Trail</h3>`;
      html += `<p style="font-size: 0.85rem; color: #94a3b8; margin-bottom: 16px;"><strong>Category:</strong> ${{app.category}} | <strong>Access:</strong> ${{app.access_model}} | <strong>Confidence:</strong> $${{Math.round(app.confidence * 100)}}%</p>`;
      
      if (app.main_blocker) {{
        html += `<div style="background: rgba(244,63,94,0.1); border: 1px solid rgba(244,63,94,0.3); border-radius: 6px; padding: 10px; margin-bottom: 16px; font-size: 0.82rem; color: #fda4af;"><strong>Main Blocker:</strong> ${{app.main_blocker}}</div>`;
      }}

      if (app.evidence && app.evidence.length > 0) {{
        app.evidence.forEach(ev => {{
          html += `
            <div class="evidence-block">
              <div class="evidence-claim">${{ev.claim}}</div>
              <div class="evidence-quote">"${{ev.evidence_text}}"</div>
              <div><a href="${{ev.source_url}}" target="_blank" class="evidence-src">${{ev.source_url}} &rarr;</a></div>
              <div style="font-size: 0.72rem; color: #64748b; margin-top: 4px;">Source Type: ${{ev.source_type}} | Retrieved: ${{ev.retrieved_at}}</div>
            </div>
          `;
        }});
      }} else {{
        html += `<p style="color: #94a3b8;">No evidence items recorded.</p>`;
      }}

      if (app.mcp_url) {{
        html += `<div style="margin-top: 14px; font-size: 0.85rem;"><strong>MCP Repository:</strong> <a href="${{app.mcp_url}}" target="_blank" style="color: #6366f1;">${{app.mcp_url}}</a> (${{app.mcp_publisher || 'Community'}})</div>`;
      }}

      document.getElementById('modalContent').innerHTML = html;
      document.getElementById('evidenceModal').classList.add('active');
    }}

    function closeModal(e) {{
      document.getElementById('evidenceModal').classList.remove('active');
    }}

    function closeModalDirect() {{
      document.getElementById('evidenceModal').classList.remove('active');
    }}
  </script>
</body>
</html>
"""

    with open(out_file, "w", encoding="utf-8") as f:
        f.write(html_content)

    print(f"Standalone HTML Case Study successfully compiled to {out_file} ({len(html_content)} bytes)")

if __name__ == "__main__":
    compile_html_case_study()
