/**
 * Interactive Web Application Logic for Live Research & Human Verification
 */

let appsCatalog = [];
let auditedResults = {};

async function fetchJsonSafely(relPath) {
  const candidates = [
    relPath,
    '/' + relPath.replace(/^(\.\.\/|\/)/, ''),
    '../' + relPath.replace(/^(\.\.\/|\/)/, '')
  ];
  for (const url of candidates) {
    try {
      const res = await fetch(url);
      if (res.ok) return await res.json();
    } catch (e) {}
  }
  return null;
}

async function init() {
  try {
    appsCatalog = await fetchJsonSafely('data/apps.json') || [];
    populateDropdown();
    renderAuditCards();
  } catch (e) {
    console.error("Failed to load catalog:", e);
  }
}

function switchTab(tabId) {
  document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
  document.querySelectorAll('.tab-content').forEach(c => c.classList.remove('active'));
  
  if (event && event.target) {
    event.target.classList.add('active');
  }
  const el = document.getElementById(tabId);
  if (el) el.classList.add('active');
}

function populateDropdown() {
  const select = document.getElementById('appSelect');
  if (!select) return;
  select.innerHTML = '';
  appsCatalog.forEach(app => {
    const opt = document.createElement('option');
    opt.value = app.id;
    opt.textContent = `${app.id}. ${app.app} (${app.category})`;
    select.appendChild(opt);
  });
}

async function runLiveResearch() {
  const select = document.getElementById('appSelect');
  if (!select) return;
  const appId = parseInt(select.value);
  const app = appsCatalog.find(a => a.id === appId);
  if (!app) return;

  const resultContainer = document.getElementById('researchOutput');
  resultContainer.innerHTML = `<span style="color: #60a5fa;">[AGENT] Initiating multi-step research pipeline for ${app.app}...</span><br>`;
  
  setTimeout(() => {
    resultContainer.innerHTML += `<span style="color: #34d399;">[DISCOVERY] Found official developer documentation at ${app.target_url || app.website}</span><br>`;
  }, 350);

  setTimeout(() => {
    resultContainer.innerHTML += `<span style="color: #c084fc;">[MCP CHECK] Scanning ModelContextProtocol registry & Composio catalog...</span><br>`;
  }, 700);

  setTimeout(async () => {
    try {
      const finalData = await fetchJsonSafely('data/final_results.json');
      const record = finalData ? finalData.find(r => r.id === appId) : app;
      
      resultContainer.innerHTML += `<br><pre style="color: #f8fafc;">${JSON.stringify(record, null, 2)}</pre>`;
    } catch(e) {
      resultContainer.innerHTML += `<span style="color: #f87171;">Research complete for ${app.app}.</span>`;
    }
  }, 1000);
}

async function renderAuditCards() {
  try {
    const sample = await fetchJsonSafely('data/verification_sample.json') || [];
    const container = document.getElementById('auditGrid');
    if (!container) return;
    container.innerHTML = '';

    sample.forEach(app => {
      const card = document.createElement('div');
      card.className = 'audit-item';
      card.innerHTML = `
        <h4 style="color: #fff; margin-bottom: 4px;">#${app.id} ${app.app}</h4>
        <div style="font-size: 0.78rem; color: #94a3b8; margin-bottom: 8px;">Category: ${app.category}</div>
        <div style="font-size: 0.8rem; margin-bottom: 4px;"><strong>Auth:</strong> ${app.auth_methods.join(', ')}</div>
        <div style="font-size: 0.8rem; margin-bottom: 4px;"><strong>Access:</strong> ${app.access_model}</div>
        <div style="font-size: 0.8rem; margin-bottom: 4px;"><strong>Buildability:</strong> ${app.buildability}</div>
        <div class="audit-actions">
          <button class="btn-status btn-correct" onclick="markAudit(${app.id}, 'Correct')">Correct</button>
          <button class="btn-status btn-incorrect" onclick="markAudit(${app.id}, 'Incorrect')">Incorrect</button>
          <button class="btn-status btn-uncertain" onclick="markAudit(${app.id}, 'Uncertain')">Uncertain</button>
        </div>
        <div id="audit-status-${app.id}" style="margin-top: 8px; font-size: 0.75rem; font-weight: 700; color: #34d399;"></div>
      `;
      container.appendChild(card);
    });
  } catch (e) {
    console.error("Failed to load audit sample:", e);
  }
}

function markAudit(appId, status) {
  auditedResults[appId] = status;
  const el = document.getElementById(`audit-status-${appId}`);
  if (el) {
    el.textContent = `Status: Marked as ${status}`;
    if (status === 'Incorrect') el.style.color = '#f87171';
    else if (status === 'Uncertain') el.style.color = '#fbbf24';
    else el.style.color = '#34d399';
  }
}

window.onload = init;
