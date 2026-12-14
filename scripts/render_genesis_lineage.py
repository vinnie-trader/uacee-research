#!/usr/bin/env python3
"""Render the interactive, print/PDF-ready GENESIS-35 Question Lineage Explorer."""

from __future__ import annotations

import json
import os
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BANK_PATH = ROOT / "library" / "genesis-35-question-bank.json"
HTML_OUT = ROOT / "library" / "genesis-35-lineage.html"
PDF_OUT = ROOT / "library" / "genesis-35-lineage.pdf"
CHROME_BIN = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"


HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="en" data-theme="dark">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>GENESIS-35 // Research-to-Question Lineage Explorer</title>
  <style>
    :root {
      --bg: #0b0e14;
      --surface: #121722;
      --surface-2: #181f2e;
      --border: #252f44;
      --fg: #e6edf7;
      --muted: #94a3b8;
      --accent: #38bdf8;
      --shadow: 0 10px 30px rgba(0, 0, 0, 0.35);
      --c-st: #38bdf8;
      --c-bd: #a78bfa;
      --c-sm: #34d399;
      --c-ae: #fbbf24;
      --c-sr: #fb7185;
      --c-re: #2dd4bf;
    }
    [data-theme="light"] {
      --bg: #f8fafc;
      --surface: #ffffff;
      --surface-2: #f1f5f9;
      --border: #cbd5e1;
      --fg: #0f172a;
      --muted: #475569;
      --accent: #0284c7;
      --shadow: 0 4px 16px rgba(15, 23, 42, 0.08);
      --c-st: #0284c7;
      --c-bd: #7c3aed;
      --c-sm: #059669;
      --c-ae: #d97706;
      --c-sr: #e11d48;
      --c-re: #0d9488;
    }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      font-family: -apple-system, BlinkMacSystemFont, "Inter", "Segoe UI", sans-serif;
      background: var(--bg);
      color: var(--fg);
      line-height: 1.45;
      font-size: 13px;
    }
    .mono { font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }
    .shell { max-width: 1480px; margin: 0 auto; padding: 18px 22px 44px; }
    header {
      display: flex; justify-content: space-between; align-items: flex-start; gap: 16px;
      flex-wrap: wrap; margin-bottom: 16px; padding-bottom: 14px; border-bottom: 1px solid var(--border);
    }
    h1 { margin: 2px 0 4px; font-size: 21px; font-weight: 700; letter-spacing: -0.02em; }
    h2 { margin: 0 0 4px; font-size: 14.5px; font-weight: 700; }
    .sub { color: var(--muted); font-size: 12px; margin: 0 0 12px; }
    .actions { display: flex; gap: 8px; flex-wrap: wrap; align-items: center; }
    .btn {
      background: var(--surface-2); color: var(--fg); border: 1px solid var(--border);
      padding: 6px 11px; border-radius: 7px; font-size: 12px; font-weight: 600; cursor: pointer;
    }
    .btn:hover { border-color: var(--accent); color: var(--accent); }
    .btn-primary { background: var(--accent); color: #04121d; border-color: var(--accent); }
    .btn-primary:hover { opacity: 0.9; color: #04121d; }
    .kpi-strip {
      display: grid; grid-template-columns: repeat(6, minmax(120px, 1fr)); gap: 10px; margin-bottom: 14px;
    }
    .kpi {
      background: var(--surface); border: 1px solid var(--border); border-radius: 10px;
      padding: 11px 14px; box-shadow: var(--shadow);
    }
    .kpi-label { font-size: 10.5px; text-transform: uppercase; letter-spacing: 0.06em; color: var(--muted); }
    .kpi-val { font-size: 22px; font-weight: 800; margin-top: 2px; }
    .card {
      background: var(--surface); border: 1px solid var(--border); border-radius: 12px;
      padding: 16px; margin-bottom: 16px; box-shadow: var(--shadow);
    }
    .toolbar {
      display: flex; gap: 8px; flex-wrap: wrap; align-items: center; margin-bottom: 12px;
    }
    .search-box {
      flex: 1 1 240px; min-width: 200px; background: var(--surface-2); color: var(--fg);
      border: 1px solid var(--border); border-radius: 7px; padding: 7px 11px; font-size: 12.5px;
    }
    .search-box:focus { outline: none; border-color: var(--accent); }
    .chip {
      background: var(--surface-2); color: var(--muted); border: 1px solid var(--border);
      padding: 4px 10px; border-radius: 999px; font-size: 11.5px; font-weight: 600; cursor: pointer;
      display: inline-flex; align-items: center; gap: 5px;
    }
    .chip.active { background: var(--accent); color: #04121d; border-color: var(--accent); }
    .dot { width: 8px; height: 8px; border-radius: 50%; display: inline-block; }
    .pill {
      display: inline-block; padding: 2px 7px; border-radius: 999px; font-size: 10.5px; font-weight: 600;
      border: 1px solid var(--border); background: var(--surface-2); color: var(--fg);
    }
    .pill-fast { border-color: #10b981; color: #10b981; }
    .pill-deep { border-color: #64748b; color: var(--muted); }
    .lineage-wrap { width: 100%; overflow-x: auto; }
    svg text { stroke: none !important; text-rendering: geometricPrecision; }
    .node-group { cursor: pointer; transition: opacity 0.15s ease; }
    .node-group.dimmed { opacity: 0.18; }
    .link-path { fill: none; transition: opacity 0.15s ease, stroke-width 0.15s ease; cursor: pointer; }
    .link-path.dimmed { opacity: 0.04 !important; }
    .link-path.hi { opacity: 0.82 !important; }
    .active-banner {
      display: none; align-items: center; justify-content: space-between; gap: 10px;
      padding: 8px 12px; border-radius: 8px; background: var(--surface-2);
      border: 1px solid var(--accent); margin-bottom: 10px; font-size: 12px;
    }
    .active-banner.show { display: flex; }
    .split-layout { display: grid; grid-template-columns: 1.25fr 1fr; gap: 16px; align-items: start; }
    table { width: 100%; border-collapse: collapse; font-size: 12px; }
    th {
      text-align: left; padding: 8px 8px; border-bottom: 1px solid var(--border);
      color: var(--muted); font-size: 11px; text-transform: uppercase; letter-spacing: 0.05em;
    }
    td { padding: 8px 8px; border-bottom: 1px solid var(--border); vertical-align: top; }
    tbody tr { cursor: pointer; }
    tbody tr:hover { background: var(--surface-2); }
    tbody tr.selected { background: rgba(56, 189, 248, 0.14); }
    .drawer {
      background: var(--surface-2); border: 1px solid var(--border); border-radius: 10px;
      padding: 14px; position: sticky; top: 14px;
    }
    .code-box {
      background: var(--bg); border: 1px solid var(--border); border-radius: 7px;
      padding: 10px; font-size: 11px; white-space: pre-wrap; word-break: break-word;
      max-height: 220px; overflow: auto; margin: 6px 0 10px;
    }
    .paper-tag {
      display: inline-block; margin: 2px 4px 2px 0; padding: 2px 7px; border-radius: 5px;
      background: var(--surface); border: 1px solid var(--border); font-size: 11px;
    }
    .notice-bar {
      display: none; align-items: center; justify-content: space-between; gap: 10px;
      padding: 8px 12px; border-radius: 8px; border: 1px solid #f59e0b;
      background: rgba(245, 158, 11, 0.12); margin-bottom: 12px; font-size: 12px;
    }
    .print-only { display: none; }
    @media (max-width: 1050px) {
      .kpi-strip { grid-template-columns: repeat(3, 1fr); }
      .split-layout { grid-template-columns: 1fr; }
    }
    @media print {
      @page { size: A4 landscape; margin: 10mm; }
      :root, [data-theme="dark"], [data-theme="light"] {
        --bg: #ffffff !important;
        --surface: #ffffff !important;
        --surface-2: #f8fafc !important;
        --border: #cbd5e1 !important;
        --fg: #0f172a !important;
        --muted: #475569 !important;
        --accent: #0284c7 !important;
        --shadow: none !important;
        --c-st: #0284c7 !important;
        --c-bd: #7c3aed !important;
        --c-sm: #059669 !important;
        --c-ae: #d97706 !important;
        --c-sr: #e11d48 !important;
        --c-re: #0d9488 !important;
      }
      body { background: #ffffff !important; color: #0f172a !important; font-size: 10.5px; }
      .no-print { display: none !important; }
      .print-only { display: block !important; }
      .shell { max-width: 100%; padding: 0; }
      .card { box-shadow: none; break-inside: avoid; page-break-inside: avoid; padding: 10px 12px; }
      .page-break { page-break-before: always; break-before: page; }
      .split-layout { display: block; }
      .drawer { display: none !important; }
      td, th { padding: 5px 6px; font-size: 9.5px; }
    }
  </style>
</head>
<body>
  <div class="shell">
    <header>
      <div>
        <div class="mono" style="font-size:11px;color:var(--accent);text-transform:uppercase;letter-spacing:.08em">
          UACEE Research // GENESIS-35 Traceability Matrix
        </div>
        <h1>GENESIS-35 Unified Question Bank v1.0 — Lineage Explorer</h1>
        <p class="sub" style="margin:0">
          Single source of truth mapping all <strong>35 foundational papers (RP-001…RP-035)</strong> → <strong>6 Research Topics</strong> → <strong>Question Categories</strong> → <strong>108 Deterministic UACEE Oracles</strong> (98 GENESIS-35 + 10 classified UACEE Core).
        </p>
      </div>
      <div class="actions no-print">
        <button id="btn-reset" class="btn" type="button">Reset Selection</button>
        <button id="btn-theme" class="btn" type="button">Light / Dark</button>
        <button id="btn-pdf" class="btn btn-primary" type="button">Export / Print PDF</button>
      </div>
    </header>

    <div id="iframe-notice" class="notice-bar no-print">
      <span>Print dialog is blocked inside embedded side-panes. Your pre-rendered PDF is ready at <code class="mono">library/genesis-35-lineage.pdf</code> — open it in Preview/Chrome or open this HTML file in Chrome.</span>
      <button class="btn" type="button" onclick="document.getElementById('iframe-notice').style.display='none'">Dismiss</button>
    </div>

    <section id="kpi-strip" class="kpi-strip"></section>

    <section class="card">
      <div style="display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap;margin-bottom:6px">
        <div>
          <h2>4-Tier Lineage Flow: Papers → Topics → Question Categories → Oracle Types</h2>
          <p class="sub" style="margin:0">Click any Paper, Topic, Category, or Oracle node to trace its exact upstream &amp; downstream lineage and filter the Question Bank below.</p>
        </div>
        <div class="mono" style="font-size:11px;color:var(--muted)" id="flow-legend"></div>
      </div>
      <div id="active-banner" class="active-banner no-print">
        <span id="active-banner-text"></span>
        <button class="btn" type="button" id="btn-clear-banner">Clear Filter</button>
      </div>
      <div class="lineage-wrap" id="lineage-svg-wrap"></div>
    </section>

    <section class="card page-break">
      <div style="display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap;margin-bottom:10px">
        <div>
          <h2>Compiled GENESIS-35 Deterministic Question Bank</h2>
          <p class="sub" style="margin:0">Every question is paired with a verified UACEE v2 deterministic oracle and linked back to its source GENESIS-35 paper(s).</p>
        </div>
        <span id="q-count" class="pill mono"></span>
      </div>

      <div class="toolbar no-print">
        <input id="search-input" class="search-box" type="text" placeholder="⌘K Search by Paper ID (e.g. RP-006), topic, category, prompt, or oracle..." />
        <button class="chip active" data-tier="ALL" type="button">All (108)</button>
        <button class="chip" data-tier="fast-screen" type="button">Fast Screen (24)</button>
        <button class="chip" data-tier="uacee-core" type="button">Original Core (10)</button>
        <button class="chip" data-tier="deep" type="button">Deep Only (84)</button>
      </div>
      <div id="topic-chips" class="toolbar no-print" style="margin-top:-4px"></div>

      <div class="split-layout">
        <div style="overflow-x:auto">
          <table>
            <thead>
              <tr>
                <th>ID</th>
                <th>Topic &amp; Category</th>
                <th>Papers</th>
                <th>Oracle</th>
                <th>Tier</th>
                <th>Prompt Summary</th>
              </tr>
            </thead>
            <tbody id="q-tbody"></tbody>
          </table>
        </div>
        <aside id="q-drawer" class="drawer no-print"></aside>
      </div>
    </section>

    <section class="card print-only page-break">
      <h2>GENESIS-35 Paper-to-Question Coverage Register (All 35 Papers)</h2>
      <p class="sub">Complete audit mapping from RP-001 through RP-035 to generated UACEE benchmark questions.</p>
      <table>
        <thead>
          <tr>
            <th>Paper ID</th>
            <th>Title (Year)</th>
            <th>Topics</th>
            <th>Questions</th>
            <th>Question IDs</th>
          </tr>
        </thead>
        <tbody id="paper-register-tbody"></tbody>
      </table>
    </section>
  </div>

  <script>
    const BANK = __BANK_JSON__;

    const TOPIC_COLORS = {
      'Software testing': 'var(--c-st)',
      'Benchmark design': 'var(--c-bd)',
      'Statistics and measurement': 'var(--c-sm)',
      'Agent evaluation': 'var(--c-ae)',
      'Security and operational risk': 'var(--c-sr)',
      'Runtime and efficiency': 'var(--c-re)'
    };
    const TOPIC_ORDER = [
      'Software testing',
      'Benchmark design',
      'Statistics and measurement',
      'Agent evaluation',
      'Security and operational risk',
      'Runtime and efficiency'
    ];
    const ORACLE_ORDER = ['command', 'json-schema', 'trimmed-text', 'exact-text', 'regex'];

    const PAPER_MAP = Object.fromEntries(BANK.papers.map(p => [p.id, p]));

    let activeSelection = null; // { kind: 'paper'|'topic'|'category'|'oracle', id: string }
    let activeTopic = 'ALL';
    let activeTier = 'ALL';
    let searchQuery = '';
    let selectedQuestionId = BANK.questions[0]?.id || null;

    function esc(s) {
      return String(s ?? '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
    }

    // KPI strip
    document.getElementById('kpi-strip').innerHTML = [
      ['GENESIS Papers', BANK.stats.coveredPapers + ' / ' + BANK.stats.totalPapers],
      ['Research Topics', BANK.stats.totalTopics],
      ['Question Categories', BANK.stats.totalCategories],
      ['Unified v1.0 Bank', BANK.stats.totalQuestions + ' Qs'],
      ['Fast Screen / Core', BANK.stats.fastScreenQuestions + ' / ' + (BANK.stats.originUaceeCore || 0)],
      ['Deterministic Oracles', '100%']
    ].map(([k, v]) => '<div class="kpi"><div class="kpi-label mono">' + esc(k) + '</div><div class="kpi-val mono">' + esc(v) + '</div></div>').join('');

    // Topic chips
    const topicChipsEl = document.getElementById('topic-chips');
    topicChipsEl.innerHTML = '<button class="chip active" data-topic="ALL" type="button">All Topics</button>' +
      TOPIC_ORDER.map(t =>
        '<button class="chip" data-topic="' + esc(t) + '" type="button">' +
        '<span class="dot" style="background:' + TOPIC_COLORS[t] + '"></span>' + esc(t) +
        ' (' + (BANK.stats.byTopic[t] || 0) + ')</button>'
      ).join('');

    topicChipsEl.querySelectorAll('button[data-topic]').forEach(btn => {
      btn.addEventListener('click', () => {
        activeTopic = btn.dataset.topic;
        activeSelection = activeTopic === 'ALL' ? null : { kind: 'topic', id: activeTopic };
        topicChipsEl.querySelectorAll('button').forEach(b => b.classList.toggle('active', b.dataset.topic === activeTopic));
        renderAll();
      });
    });

    document.querySelectorAll('button[data-tier]').forEach(btn => {
      btn.addEventListener('click', () => {
        activeTier = btn.dataset.tier;
        document.querySelectorAll('button[data-tier]').forEach(b => b.classList.toggle('active', b.dataset.tier === activeTier));
        renderTable();
      });
    });

    document.getElementById('search-input').addEventListener('input', (e) => {
      searchQuery = e.target.value.trim().toLowerCase();
      renderTable();
    });

    window.addEventListener('keydown', (e) => {
      if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k') {
        e.preventDefault();
        document.getElementById('search-input').focus();
      }
    });

    function clearSelection() {
      activeSelection = null;
      activeTopic = 'ALL';
      activeTier = 'ALL';
      searchQuery = '';
      document.getElementById('search-input').value = '';
      topicChipsEl.querySelectorAll('button').forEach(b => b.classList.toggle('active', b.dataset.topic === 'ALL'));
      document.querySelectorAll('button[data-tier]').forEach(b => b.classList.toggle('active', b.dataset.tier === 'ALL'));
      renderAll();
    }

    document.getElementById('btn-reset').addEventListener('click', clearSelection);
    document.getElementById('btn-clear-banner').addEventListener('click', clearSelection);

    document.getElementById('btn-theme').addEventListener('click', () => {
      const root = document.documentElement;
      root.setAttribute('data-theme', root.getAttribute('data-theme') === 'light' ? 'dark' : 'light');
    });

    document.getElementById('btn-pdf').addEventListener('click', () => {
      if (window.self !== window.top) {
        document.getElementById('iframe-notice').style.display = 'flex';
        return;
      }
      const root = document.documentElement;
      const prev = root.getAttribute('data-theme') || 'dark';
      const restore = () => { root.setAttribute('data-theme', prev); window.removeEventListener('afterprint', restore); };
      window.addEventListener('afterprint', restore);
      root.setAttribute('data-theme', 'light');
      setTimeout(() => { window.print(); setTimeout(restore, 1000); }, 60);
    });

    function questionMatchesSelection(q) {
      if (!activeSelection) return true;
      if (activeSelection.kind === 'paper') return q.paperIds.includes(activeSelection.id);
      if (activeSelection.kind === 'topic') return q.topic === activeSelection.id;
      if (activeSelection.kind === 'category') return (q.topic + '::' + q.category) === activeSelection.id;
      if (activeSelection.kind === 'oracle') return q.oracle.kind === activeSelection.id;
      return true;
    }

    function getFilteredQuestions() {
      return BANK.questions.filter(q => {
        if (!questionMatchesSelection(q)) return false;
        if (activeTopic !== 'ALL' && q.topic !== activeTopic) return false;
        if (activeTier === 'uacee-core' && q.origin !== 'uacee-coding-v2') return false;
        if (activeTier !== 'ALL' && activeTier !== 'uacee-core' && q.tier !== activeTier) return false;
        if (!searchQuery) return true;
        const paperTitles = q.paperIds.map(id => (PAPER_MAP[id]?.label || '') + ' ' + id).join(' ');
        const hay = (q.id + ' ' + (q.origin || '') + ' ' + q.topic + ' ' + q.category + ' ' + q.oracle.kind + ' ' + q.prompt + ' ' + q.rationale + ' ' + paperTitles).toLowerCase();
        return hay.includes(searchQuery);
      });
    }

    // Build 4-column Lineage Flow SVG
    function renderLineageSvg() {
      const W = 1380;
      const H = 820;
      const colX = { paper: 12, topic: 375, cat: 735, oracle: 1125 };
      const colW = { paper: 225, topic: 220, cat: 255, oracle: 235 };
      const topY = 36;
      const availH = H - topY - 16;

      // Papers sorted by primary topic order then ID for clean non-crossing flow
      const papersSorted = [...BANK.papers].sort((a, b) => {
        const ia = TOPIC_ORDER.indexOf(a.topics[0]);
        const ib = TOPIC_ORDER.indexOf(b.topics[0]);
        if (ia !== ib) return ia - ib;
        return a.id.localeCompare(b.id);
      });

      const paperQCounts = {};
      BANK.papers.forEach(p => paperQCounts[p.id] = 0);
      BANK.questions.forEach(q => q.paperIds.forEach(pid => paperQCounts[pid] = (paperQCounts[pid] || 0) + 1));

      // Layout Column 1: Papers (35 rows)
      const pGap = 2.6;
      const pH = (availH - pGap * (papersSorted.length - 1)) / papersSorted.length;
      const paperNodes = {};
      papersSorted.forEach((p, i) => {
        const y = topY + i * (pH + pGap);
        paperNodes[p.id] = { x: colX.paper, y, w: colW.paper, h: pH, color: TOPIC_COLORS[p.topics[0]] || 'var(--accent)', data: p, count: paperQCounts[p.id] || 0 };
      });

      // Layout Column 2: Topics (6 proportional blocks)
      const tGap = 14;
      const totalQ = BANK.questions.length;
      const tAvail = availH - tGap * (TOPIC_ORDER.length - 1);
      const topicNodes = {};
      let ty = topY;
      TOPIC_ORDER.forEach(t => {
        const c = BANK.stats.byTopic[t] || 0;
        const h = Math.max(46, (c / totalQ) * tAvail);
        topicNodes[t] = { x: colX.topic, y: ty, w: colW.topic, h, color: TOPIC_COLORS[t], count: c };
        ty += h + tGap;
      });

      // Layout Column 3: Categories grouped by topic order
      const catList = [];
      const catCounts = {};
      BANK.questions.forEach(q => {
        const key = q.topic + '::' + q.category;
        catCounts[key] = (catCounts[key] || 0) + 1;
      });
      TOPIC_ORDER.forEach(t => {
        Object.keys(catCounts).filter(k => k.startsWith(t + '::')).sort().forEach(k => {
          catList.push({ key: k, topic: t, category: k.split('::')[1], count: catCounts[k] });
        });
      });
      const cGap = 4;
      const cH = (availH - cGap * (catList.length - 1)) / catList.length;
      const catNodes = {};
      catList.forEach((c, i) => {
        const y = topY + i * (cH + cGap);
        catNodes[c.key] = { x: colX.cat, y, w: colW.cat, h: cH, color: TOPIC_COLORS[c.topic], ...c };
      });

      // Layout Column 4: Oracles (5 proportional blocks)
      const presentOracles = ORACLE_ORDER.filter(o => (BANK.stats.byOracle[o] || 0) > 0);
      const oGap = 16;
      const oAvail = availH - oGap * (presentOracles.length - 1);
      const oracleNodes = {};
      let oy = topY;
      presentOracles.forEach(o => {
        const c = BANK.stats.byOracle[o] || 0;
        const h = Math.max(48, (c / totalQ) * oAvail);
        oracleNodes[o] = { x: colX.oracle, y: oy, w: colW.oracle, h, count: c };
        oy += h + oGap;
      });

      // Build links: Paper -> Topic, Topic -> Category, Category -> Oracle
      const ptMap = new Map();
      const tcMap = new Map();
      const coMap = new Map();
      const matchedQs = BANK.questions.filter(questionMatchesSelection);
      const hiPapers = new Set();
      const hiTopics = new Set();
      const hiCats = new Set();
      const hiOracles = new Set();
      matchedQs.forEach(q => {
        q.paperIds.forEach(pid => hiPapers.add(pid));
        hiTopics.add(q.topic);
        hiCats.add(q.topic + '::' + q.category);
        hiOracles.add(q.oracle.kind);
      });

      BANK.questions.forEach(q => {
        const cKey = q.topic + '::' + q.category;
        q.paperIds.forEach(pid => {
          const k = pid + '->' + q.topic;
          ptMap.set(k, { from: pid, to: q.topic, count: (ptMap.get(k)?.count || 0) + 1 });
        });
        const k2 = q.topic + '->' + cKey;
        tcMap.set(k2, { from: q.topic, to: cKey, count: (tcMap.get(k2)?.count || 0) + 1 });
        const k3 = cKey + '->' + q.oracle.kind;
        coMap.set(k3, { from: cKey, to: q.oracle.kind, count: (coMap.get(k3)?.count || 0) + 1 });
      });

      function bezier(x1, y1, x2, y2) {
        const mx = (x1 + x2) / 2;
        return 'M ' + x1 + ' ' + y1 + ' C ' + mx + ' ' + y1 + ', ' + mx + ' ' + y2 + ', ' + x2 + ' ' + y2;
      }

      const isFiltered = activeSelection !== null;
      let svg = '<svg viewBox="0 0 ' + W + ' ' + H + '" style="width:100%;height:auto;min-width:980px">';
      // Column headers
      svg += '<text x="' + colX.paper + '" y="20" fill="var(--muted)" font-size="11" font-weight="700" class="mono">1. GENESIS-35 PAPERS (35)</text>';
      svg += '<text x="' + colX.topic + '" y="20" fill="var(--muted)" font-size="11" font-weight="700" class="mono">2. RESEARCH TOPICS (6)</text>';
      svg += '<text x="' + colX.cat + '" y="20" fill="var(--muted)" font-size="11" font-weight="700" class="mono">3. QUESTION CATEGORIES (' + catList.length + ')</text>';
      svg += '<text x="' + colX.oracle + '" y="20" fill="var(--muted)" font-size="11" font-weight="700" class="mono">4. DETERMINISTIC ORACLES (' + totalQ + ')</text>';

      // Links: Paper -> Topic
      ptMap.forEach(l => {
        const a = paperNodes[l.from], b = topicNodes[l.to];
        if (!a || !b) return;
        const active = hiPapers.has(l.from) && hiTopics.has(l.to);
        const cls = 'link-path' + (isFiltered ? (active ? ' hi' : ' dimmed') : '');
        const sw = Math.min(4.5, 1 + l.count * 0.65);
        svg += '<path class="' + cls + '" d="' + bezier(a.x + a.w, a.y + a.h / 2, b.x, b.y + b.h / 2) + '" stroke="' + b.color + '" stroke-opacity="0.28" stroke-width="' + sw + '" />';
      });

      // Links: Topic -> Category
      tcMap.forEach(l => {
        const a = topicNodes[l.from], b = catNodes[l.to];
        if (!a || !b) return;
        const active = hiTopics.has(l.from) && hiCats.has(l.to);
        const cls = 'link-path' + (isFiltered ? (active ? ' hi' : ' dimmed') : '');
        const sw = Math.min(8, 1.5 + l.count * 0.9);
        svg += '<path class="' + cls + '" d="' + bezier(a.x + a.w, a.y + a.h / 2, b.x, b.y + b.h / 2) + '" stroke="' + a.color + '" stroke-opacity="0.34" stroke-width="' + sw + '" />';
      });

      // Links: Category -> Oracle
      coMap.forEach(l => {
        const a = catNodes[l.from], b = oracleNodes[l.to];
        if (!a || !b) return;
        const active = hiCats.has(l.from) && hiOracles.has(l.to);
        const cls = 'link-path' + (isFiltered ? (active ? ' hi' : ' dimmed') : '');
        const sw = Math.min(7, 1.2 + l.count * 0.85);
        svg += '<path class="' + cls + '" d="' + bezier(a.x + a.w, a.y + a.h / 2, b.x, b.y + b.h / 2) + '" stroke="' + a.color + '" stroke-opacity="0.30" stroke-width="' + sw + '" />';
      });

      // Nodes: Papers
      papersSorted.forEach(p => {
        const n = paperNodes[p.id];
        const dim = isFiltered && !hiPapers.has(p.id);
        const sel = activeSelection?.kind === 'paper' && activeSelection.id === p.id;
        const shortLbl = p.label.length > 23 ? p.label.slice(0, 22) + '…' : p.label;
        svg += '<g class="node-group' + (dim ? ' dimmed' : '') + '" data-kind="paper" data-id="' + esc(p.id) + '">' +
          '<rect x="' + n.x + '" y="' + n.y + '" width="' + n.w + '" height="' + n.h + '" rx="4" fill="var(--surface-2)" stroke="' + (sel ? 'var(--accent)' : n.color) + '" stroke-width="' + (sel ? 2 : 1) + '" />' +
          '<rect x="' + n.x + '" y="' + n.y + '" width="4" height="' + n.h + '" rx="2" fill="' + n.color + '" />' +
          '<text x="' + (n.x + 9) + '" y="' + (n.y + n.h * 0.68) + '" fill="var(--fg)" font-size="9.5" font-weight="600" class="mono">' + esc(p.id) + '</text>' +
          '<text x="' + (n.x + 54) + '" y="' + (n.y + n.h * 0.68) + '" fill="var(--muted)" font-size="9">' + esc(shortLbl) + '</text>' +
          '<text x="' + (n.x + n.w - 6) + '" y="' + (n.y + n.h * 0.68) + '" text-anchor="end" fill="' + n.color + '" font-size="9" font-weight="700" class="mono">' + n.count + '</text>' +
          '<title>' + esc(p.id + ' (' + p.year + '): ' + p.label + ' — ' + n.count + ' linked questions') + '</title>' +
          '</g>';
      });

      // Nodes: Topics
      TOPIC_ORDER.forEach(t => {
        const n = topicNodes[t];
        const dim = isFiltered && !hiTopics.has(t);
        const sel = activeSelection?.kind === 'topic' && activeSelection.id === t;
        const pCount = BANK.papers.filter(p => p.topics.includes(t)).length;
        svg += '<g class="node-group' + (dim ? ' dimmed' : '') + '" data-kind="topic" data-id="' + esc(t) + '">' +
          '<rect x="' + n.x + '" y="' + n.y + '" width="' + n.w + '" height="' + n.h + '" rx="8" fill="var(--surface-2)" stroke="' + (sel ? 'var(--fg)' : n.color) + '" stroke-width="' + (sel ? 2.2 : 1.4) + '" />' +
          '<rect x="' + n.x + '" y="' + n.y + '" width="6" height="' + n.h + '" rx="3" fill="' + n.color + '" />' +
          '<text x="' + (n.x + 14) + '" y="' + (n.y + n.h / 2 - 4) + '" fill="var(--fg)" font-size="12" font-weight="700">' + esc(t) + '</text>' +
          '<text x="' + (n.x + 14) + '" y="' + (n.y + n.h / 2 + 13) + '" fill="var(--muted)" font-size="10.5" class="mono">' + pCount + ' papers · ' + n.count + ' questions</text>' +
          '</g>';
      });

      // Nodes: Categories
      catList.forEach(c => {
        const n = catNodes[c.key];
        const dim = isFiltered && !hiCats.has(c.key);
        const sel = activeSelection?.kind === 'category' && activeSelection.id === c.key;
        svg += '<g class="node-group' + (dim ? ' dimmed' : '') + '" data-kind="category" data-id="' + esc(c.key) + '">' +
          '<rect x="' + n.x + '" y="' + n.y + '" width="' + n.w + '" height="' + n.h + '" rx="5" fill="var(--surface-2)" stroke="' + (sel ? 'var(--fg)' : n.color) + '" stroke-width="' + (sel ? 2 : 1) + '" />' +
          '<rect x="' + n.x + '" y="' + n.y + '" width="4" height="' + n.h + '" rx="2" fill="' + n.color + '" />' +
          '<text x="' + (n.x + 10) + '" y="' + (n.y + n.h * 0.66) + '" fill="var(--fg)" font-size="10.5" font-weight="600" class="mono">' + esc(c.category) + '</text>' +
          '<text x="' + (n.x + n.w - 8) + '" y="' + (n.y + n.h * 0.66) + '" text-anchor="end" fill="' + n.color + '" font-size="10" font-weight="700" class="mono">' + n.count + ' Q</text>' +
          '</g>';
      });

      // Nodes: Oracles
      const oracleLabels = {
        'command': 'Executable Python Command',
        'json-schema': 'Strict JSON Schema (Ajv)',
        'trimmed-text': 'Deterministic Trimmed Text',
        'exact-text': 'Exact Character Match',
        'regex': 'Regex Pattern Match'
      };
      presentOracles.forEach(o => {
        const n = oracleNodes[o];
        const dim = isFiltered && !hiOracles.has(o);
        const sel = activeSelection?.kind === 'oracle' && activeSelection.id === o;
        svg += '<g class="node-group' + (dim ? ' dimmed' : '') + '" data-kind="oracle" data-id="' + esc(o) + '">' +
          '<rect x="' + n.x + '" y="' + n.y + '" width="' + n.w + '" height="' + n.h + '" rx="8" fill="var(--surface-2)" stroke="' + (sel ? 'var(--accent)' : 'var(--border)') + '" stroke-width="' + (sel ? 2.2 : 1.4) + '" />' +
          '<text x="' + (n.x + 12) + '" y="' + (n.y + n.h / 2 - 4) + '" fill="var(--fg)" font-size="11.5" font-weight="700" class="mono">' + esc(o) + '</text>' +
          '<text x="' + (n.x + 12) + '" y="' + (n.y + n.h / 2 + 12) + '" fill="var(--muted)" font-size="10">' + esc(oracleLabels[o] || o) + ' (' + n.count + ')</text>' +
          '</g>';
      });

      svg += '</svg>';
      const wrap = document.getElementById('lineage-svg-wrap');
      wrap.innerHTML = svg;

      wrap.querySelectorAll('.node-group').forEach(g => {
        g.addEventListener('click', () => {
          const kind = g.dataset.kind;
          const id = g.dataset.id;
          if (activeSelection && activeSelection.kind === kind && activeSelection.id === id) {
            activeSelection = null;
          } else {
            activeSelection = { kind, id };
          }
          activeTopic = (activeSelection?.kind === 'topic') ? activeSelection.id : 'ALL';
          topicChipsEl.querySelectorAll('button').forEach(b => b.classList.toggle('active', b.dataset.topic === activeTopic));
          renderAll();
        });
      });

      const banner = document.getElementById('active-banner');
      if (activeSelection) {
        let desc = '';
        if (activeSelection.kind === 'paper') {
          const p = PAPER_MAP[activeSelection.id];
          desc = 'Tracing Paper ' + p.id + ' (' + p.year + '): ' + p.label + ' — ' + matchedQs.length + ' generated questions';
        } else if (activeSelection.kind === 'topic') {
          desc = 'Tracing Research Topic: ' + activeSelection.id + ' — ' + matchedQs.length + ' questions across ' + hiPapers.size + ' papers';
        } else if (activeSelection.kind === 'category') {
          const [t, c] = activeSelection.id.split('::');
          desc = 'Tracing Category: ' + c + ' (' + t + ') — ' + matchedQs.length + ' questions';
        } else {
          desc = 'Tracing Oracle Type: ' + activeSelection.id + ' — ' + matchedQs.length + ' questions';
        }
        document.getElementById('active-banner-text').textContent = desc;
        banner.classList.add('show');
      } else {
        banner.classList.remove('show');
      }
    }

    function renderTable() {
      const qs = getFilteredQuestions();
      document.getElementById('q-count').textContent = qs.length + ' of ' + BANK.questions.length + ' questions';
      if (qs.length && !qs.some(q => q.id === selectedQuestionId)) {
        selectedQuestionId = qs[0].id;
      }
      const tbody = document.getElementById('q-tbody');
      tbody.innerHTML = qs.map(q => {
        const sel = q.id === selectedQuestionId ? 'selected' : '';
        const col = TOPIC_COLORS[q.topic] || 'var(--accent)';
        const snippet = q.prompt.replace(/\s+/g, ' ').slice(0, 95) + (q.prompt.length > 95 ? '…' : '');
        return '<tr data-qid="' + esc(q.id) + '" class="' + sel + '">' +
          '<td class="mono" style="font-weight:700;white-space:nowrap">' + esc(q.id) + '</td>' +
          '<td><div style="font-weight:600;color:' + col + '">' + esc(q.topic) + '</div><div class="mono" style="font-size:11px;color:var(--muted)">' + esc(q.category) + '</div></td>' +
          '<td class="mono" style="white-space:nowrap">' + q.paperIds.map(id => '<span class="pill">' + esc(id) + '</span>').join(' ') + '</td>' +
          '<td class="mono">' + esc(q.oracle.kind) + '</td>' +
          '<td><span class="pill ' + (q.tier === 'fast-screen' ? 'pill-fast' : 'pill-deep') + '">' + (q.tier === 'fast-screen' ? 'Fast' : 'Deep') + '</span>' +
          (q.origin === 'uacee-coding-v2' ? ' <span class="pill" style="border-color:var(--accent);color:var(--accent)">Core-10</span>' : '') + '</td>' +
          '<td style="color:var(--muted)">' + esc(snippet) + '</td></tr>';
      }).join('');

      tbody.querySelectorAll('tr').forEach(tr => {
        tr.addEventListener('click', () => {
          selectedQuestionId = tr.dataset.qid;
          renderTable();
          renderDrawer();
        });
      });
      renderDrawer();
    }

    function renderDrawer() {
      const q = BANK.questions.find(x => x.id === selectedQuestionId);
      const el = document.getElementById('q-drawer');
      if (!q) { el.innerHTML = '<div style="color:var(--muted)">Select a question row to inspect its lineage and oracle.</div>'; return; }
      const papersHtml = q.paperIds.map(id => {
        const p = PAPER_MAP[id];
        return '<div class="paper-tag"><strong class="mono">' + esc(id) + '</strong> (' + esc(p?.year || '') + '): ' + esc(p?.label || '') +
          (p?.extractionTargets ? '<div style="font-size:10px;color:var(--muted)">Targets: ' + esc(p.extractionTargets) + '</div>' : '') + '</div>';
      }).join('');

      el.innerHTML =
        '<div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap">' +
          '<span class="mono" style="font-size:15px;font-weight:800">' + esc(q.id) + '</span>' +
          '<div><span class="pill ' + (q.tier === 'fast-screen' ? 'pill-fast' : 'pill-deep') + '">' + esc(q.tier) + '</span> ' +
          '<span class="pill mono">' + esc(q.difficulty) + '</span></div>' +
        '</div>' +
        '<div class="mono" style="font-size:11px;color:var(--muted);margin:4px 0 8px">' + esc(q.topic) + ' → ' + esc(q.category) + ' → ' + esc(q.oracle.kind) + '</div>' +
        '<div style="font-size:12px;margin-bottom:8px"><strong>Research Rationale:</strong> ' + esc(q.rationale) + '</div>' +
        '<div style="margin-bottom:10px"><div style="font-size:11px;font-weight:700;color:var(--muted);margin-bottom:4px">SOURCE GENESIS-35 PAPERS</div>' + papersHtml + '</div>' +
        '<div style="font-size:11px;font-weight:700;color:var(--muted)">PROMPT</div>' +
        '<pre class="code-box mono">' + esc(q.prompt) + '</pre>' +
        '<div style="font-size:11px;font-weight:700;color:var(--muted)">DETERMINISTIC ORACLE SPEC (' + esc(q.oracle.kind) + ')</div>' +
        '<pre class="code-box mono">' + esc(JSON.stringify(q.oracle, null, 2)) + '</pre>' +
        '<div style="font-size:11px;font-weight:700;color:var(--muted)">VERIFIED GOLDEN REFERENCE</div>' +
        '<pre class="code-box mono">' + esc(q.goldenAnswer) + '</pre>';
    }

    // Print-only full 35-paper coverage register
    document.getElementById('paper-register-tbody').innerHTML = BANK.papers.map(p => {
      const linked = BANK.questions.filter(q => q.paperIds.includes(p.id));
      return '<tr>' +
        '<td class="mono" style="font-weight:700">' + esc(p.id) + '</td>' +
        '<td>' + esc(p.label) + ' (' + esc(p.year) + ')</td>' +
        '<td>' + esc(p.topics.join(', ')) + '</td>' +
        '<td class="mono">' + linked.length + '</td>' +
        '<td class="mono">' + esc(linked.map(q => q.id).join(', ')) + '</td></tr>';
    }).join('');

    function renderAll() {
      renderLineageSvg();
      renderTable();
    }

    renderAll();
  </script>
</body>
</html>
"""


def main() -> None:
    bank = json.loads(BANK_PATH.read_text(encoding="utf-8"))
    safe_json = json.dumps(bank).replace("</script>", "<\\/script>")
    html = HTML_TEMPLATE.replace("__BANK_JSON__", safe_json)
    HTML_OUT.write_text(html, encoding="utf-8")
    print(f"[genesis-lineage] Wrote {HTML_OUT} ({HTML_OUT.stat().st_size // 1024} KB)")

    if os.path.exists(CHROME_BIN):
        cmd = [
            CHROME_BIN,
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            "--print-to-pdf-no-header",
            f"--print-to-pdf={PDF_OUT}",
            f"file://{HTML_OUT}",
        ]
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=30)
        print(f"[genesis-lineage] Wrote {PDF_OUT} ({PDF_OUT.stat().st_size // 1024} KB)")
    else:
        print("[genesis-lineage] Chrome not found; skipped PDF auto-render")


if __name__ == "__main__":
    main()
