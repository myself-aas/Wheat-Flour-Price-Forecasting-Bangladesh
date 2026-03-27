<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>🌾 Wheat Flour Price Forecasting — Bangladesh 2024–2030</title>
<link href="https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Mono:wght@300;400;500&family=Lora:ital,wght@0,400;0,500;1,400&display=swap" rel="stylesheet">
<style>
  :root {
    --wheat: #e8c96a;
    --wheat-light: #f5e4a8;
    --wheat-dark: #c9a83a;
    --soil: #2a1f0e;
    --soil-mid: #3d2d12;
    --soil-soft: #5a4220;
    --ink: #f0e8d8;
    --ink-muted: #b8a98a;
    --green: #4a7c59;
    --green-light: #6aab7f;
    --accent-red: #c0392b;
    --accent-blue: #2980b9;
    --surface: #1e1508;
    --surface-raised: #251a0a;
    --border: rgba(232, 201, 106, 0.18);
  }

  *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

  html { scroll-behavior: smooth; }

  body {
    background: var(--surface);
    color: var(--ink);
    font-family: 'Lora', Georgia, serif;
    font-size: 16px;
    line-height: 1.75;
    overflow-x: hidden;
  }

  /* ── NOISE TEXTURE ── */
  body::before {
    content: '';
    position: fixed;
    inset: 0;
    background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='300'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.85' numOctaves='4' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='300' height='300' filter='url(%23n)' opacity='0.035'/%3E%3C/svg%3E");
    pointer-events: none;
    z-index: 0;
  }

  /* ── SCROLLBAR ── */
  ::-webkit-scrollbar { width: 6px; }
  ::-webkit-scrollbar-track { background: var(--surface); }
  ::-webkit-scrollbar-thumb { background: var(--wheat-dark); border-radius: 3px; }

  /* ── HERO ── */
  .hero {
    position: relative;
    min-height: 100vh;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    text-align: center;
    padding: 4rem 2rem;
    overflow: hidden;
  }

  .hero-grain {
    position: absolute;
    inset: 0;
    background:
      radial-gradient(ellipse 120% 80% at 50% 0%, rgba(232,201,106,0.12) 0%, transparent 60%),
      radial-gradient(ellipse 60% 60% at 80% 80%, rgba(74,124,89,0.08) 0%, transparent 50%),
      radial-gradient(ellipse 40% 40% at 10% 60%, rgba(201,168,58,0.06) 0%, transparent 50%);
    pointer-events: none;
  }

  .field-lines {
    position: absolute;
    bottom: 0;
    left: 0; right: 0;
    height: 220px;
    background: repeating-linear-gradient(
      90deg,
      transparent 0px,
      transparent 38px,
      rgba(232,201,106,0.04) 38px,
      rgba(232,201,106,0.04) 40px
    );
    mask-image: linear-gradient(to top, rgba(0,0,0,0.4), transparent);
    pointer-events: none;
  }

  .hero-badge {
    display: inline-flex;
    align-items: center;
    gap: 0.5rem;
    background: rgba(232,201,106,0.1);
    border: 1px solid var(--border);
    border-radius: 2rem;
    padding: 0.35rem 1rem;
    font-family: 'DM Mono', monospace;
    font-size: 0.72rem;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: var(--wheat);
    margin-bottom: 2rem;
    animation: fadeUp 0.6s ease both;
  }

  .hero-badge::before { content: '●'; font-size: 0.5rem; animation: pulse 2s infinite; }

  @keyframes pulse {
    0%, 100% { opacity: 1; }
    50% { opacity: 0.3; }
  }

  .hero h1 {
    font-family: 'Syne', sans-serif;
    font-size: clamp(2.8rem, 7vw, 5.5rem);
    font-weight: 800;
    line-height: 1.05;
    letter-spacing: -0.02em;
    margin-bottom: 0.4rem;
    animation: fadeUp 0.6s 0.1s ease both;
  }

  .hero h1 .accent { color: var(--wheat); }
  .hero h1 .dim { color: var(--ink-muted); font-weight: 600; }

  .hero-sub {
    font-size: clamp(1rem, 2.5vw, 1.25rem);
    color: var(--ink-muted);
    max-width: 640px;
    margin: 1.2rem auto 2.5rem;
    font-style: italic;
    animation: fadeUp 0.6s 0.2s ease both;
  }

  .badge-row {
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    gap: 0.6rem;
    margin-bottom: 3rem;
    animation: fadeUp 0.6s 0.3s ease both;
  }

  .badge {
    display: inline-flex;
    align-items: center;
    gap: 0.4rem;
    padding: 0.3rem 0.85rem;
    border-radius: 0.3rem;
    font-family: 'DM Mono', monospace;
    font-size: 0.73rem;
    font-weight: 500;
    letter-spacing: 0.05em;
    border: 1px solid;
    transition: transform 0.2s, box-shadow 0.2s;
  }
  .badge:hover { transform: translateY(-2px); box-shadow: 0 4px 16px rgba(0,0,0,0.3); }

  .badge-python  { color: #4db8ff; border-color: rgba(77,184,255,0.3); background: rgba(77,184,255,0.07); }
  .badge-xgboost { color: var(--wheat); border-color: rgba(232,201,106,0.3); background: rgba(232,201,106,0.07); }
  .badge-jupyter { color: #f37626; border-color: rgba(243,118,38,0.3); background: rgba(243,118,38,0.07); }
  .badge-mit     { color: var(--green-light); border-color: rgba(106,171,127,0.3); background: rgba(106,171,127,0.07); }

  .hero-cta {
    display: flex;
    gap: 1rem;
    flex-wrap: wrap;
    justify-content: center;
    animation: fadeUp 0.6s 0.4s ease both;
  }

  .btn {
    display: inline-flex;
    align-items: center;
    gap: 0.5rem;
    padding: 0.75rem 1.8rem;
    border-radius: 0.4rem;
    font-family: 'Syne', sans-serif;
    font-size: 0.88rem;
    font-weight: 700;
    letter-spacing: 0.04em;
    text-decoration: none;
    cursor: pointer;
    transition: all 0.25s;
  }

  .btn-primary {
    background: var(--wheat);
    color: var(--soil);
    border: 2px solid var(--wheat);
  }
  .btn-primary:hover { background: var(--wheat-light); box-shadow: 0 0 30px rgba(232,201,106,0.4); transform: translateY(-2px); }

  .btn-secondary {
    background: transparent;
    color: var(--ink);
    border: 2px solid rgba(240,232,216,0.2);
  }
  .btn-secondary:hover { border-color: var(--wheat); color: var(--wheat); transform: translateY(-2px); }

  @keyframes fadeUp {
    from { opacity: 0; transform: translateY(20px); }
    to   { opacity: 1; transform: translateY(0); }
  }

  /* ── LAYOUT ── */
  main {
    max-width: 900px;
    margin: 0 auto;
    padding: 0 1.5rem 6rem;
    position: relative;
    z-index: 1;
  }

  /* ── SECTION HEADERS ── */
  .section-header {
    display: flex;
    align-items: center;
    gap: 1rem;
    margin: 4rem 0 1.5rem;
  }

  .section-icon {
    font-size: 1.4rem;
    width: 2.5rem;
    height: 2.5rem;
    display: flex;
    align-items: center;
    justify-content: center;
    background: rgba(232,201,106,0.1);
    border: 1px solid var(--border);
    border-radius: 0.5rem;
    flex-shrink: 0;
  }

  .section-header h2 {
    font-family: 'Syne', sans-serif;
    font-size: 1.5rem;
    font-weight: 700;
    color: var(--wheat-light);
    letter-spacing: -0.01em;
  }

  .section-line {
    flex: 1;
    height: 1px;
    background: var(--border);
  }

  /* ── CARD ── */
  .card {
    background: var(--surface-raised);
    border: 1px solid var(--border);
    border-radius: 0.75rem;
    padding: 1.5rem 2rem;
    margin-bottom: 1rem;
    transition: border-color 0.25s, box-shadow 0.25s;
  }
  .card:hover { border-color: rgba(232,201,106,0.35); box-shadow: 0 4px 24px rgba(0,0,0,0.3); }

  p { color: var(--ink-muted); margin-bottom: 0.75rem; }
  p:last-child { margin-bottom: 0; }

  strong { color: var(--ink); font-weight: 600; }
  em { font-style: italic; color: var(--wheat-light); }

  /* ── FEATURE GRID ── */
  .feature-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
    gap: 1rem;
    margin-bottom: 1rem;
  }

  .feature-card {
    background: var(--surface-raised);
    border: 1px solid var(--border);
    border-radius: 0.75rem;
    padding: 1.4rem 1.6rem;
    transition: all 0.25s;
    position: relative;
    overflow: hidden;
  }
  .feature-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 2px;
    background: linear-gradient(90deg, var(--wheat-dark), transparent);
    opacity: 0;
    transition: opacity 0.25s;
  }
  .feature-card:hover::before { opacity: 1; }
  .feature-card:hover { border-color: rgba(232,201,106,0.35); transform: translateY(-3px); box-shadow: 0 8px 32px rgba(0,0,0,0.35); }

  .feature-card .fi { font-size: 1.6rem; margin-bottom: 0.75rem; display: block; }
  .feature-card h3 {
    font-family: 'Syne', sans-serif;
    font-size: 0.95rem;
    font-weight: 700;
    color: var(--wheat-light);
    margin-bottom: 0.4rem;
  }
  .feature-card p { font-size: 0.88rem; line-height: 1.6; margin: 0; }

  /* ── PERFORMANCE TABLE ── */
  .table-wrap { overflow-x: auto; border-radius: 0.75rem; border: 1px solid var(--border); }

  table {
    width: 100%;
    border-collapse: collapse;
    font-size: 0.9rem;
    background: var(--surface-raised);
  }

  thead tr {
    background: rgba(232,201,106,0.08);
    border-bottom: 1px solid var(--border);
  }

  th {
    padding: 0.9rem 1.2rem;
    text-align: left;
    font-family: 'DM Mono', monospace;
    font-size: 0.75rem;
    font-weight: 500;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: var(--ink-muted);
  }

  td {
    padding: 0.85rem 1.2rem;
    border-bottom: 1px solid rgba(255,255,255,0.04);
    color: var(--ink-muted);
  }

  tr:last-child td { border-bottom: none; }

  .row-highlight td { color: var(--ink); background: rgba(232,201,106,0.05); }
  .row-highlight td:first-child { color: var(--wheat); font-weight: 600; font-family: 'Syne', sans-serif; }

  .metric-good { color: var(--green-light); font-family: 'DM Mono', monospace; font-weight: 500; }
  .metric-neutral { color: var(--ink-muted); font-family: 'DM Mono', monospace; }
  .metric-tag {
    display: inline-flex; align-items: center; gap: 0.3rem;
    background: rgba(74,124,89,0.15);
    color: var(--green-light);
    font-size: 0.7rem;
    font-family: 'DM Mono', monospace;
    padding: 0.15rem 0.5rem;
    border-radius: 1rem;
    border: 1px solid rgba(74,124,89,0.3);
  }

  /* ── DIRECTORY TREE ── */
  .tree-block {
    background: var(--surface-raised);
    border: 1px solid var(--border);
    border-radius: 0.75rem;
    padding: 1.5rem 1.8rem;
    font-family: 'DM Mono', monospace;
    font-size: 0.83rem;
    line-height: 1.9;
    overflow-x: auto;
  }

  .tree-block .t-dir   { color: var(--wheat); font-weight: 500; }
  .tree-block .t-file  { color: var(--ink-muted); }
  .tree-block .t-comment { color: var(--soil-soft); font-style: italic; }
  .tree-block .t-root  { color: var(--wheat-light); font-weight: 600; }

  /* ── CODE BLOCKS ── */
  .code-group { display: flex; flex-direction: column; gap: 0.75rem; }

  .code-block {
    background: #0f0a03;
    border: 1px solid var(--border);
    border-radius: 0.6rem;
    overflow: hidden;
  }

  .code-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 0.55rem 1rem;
    background: rgba(232,201,106,0.06);
    border-bottom: 1px solid var(--border);
  }

  .code-lang {
    font-family: 'DM Mono', monospace;
    font-size: 0.72rem;
    font-weight: 500;
    color: var(--wheat);
    letter-spacing: 0.08em;
    text-transform: uppercase;
  }

  .code-copy {
    font-family: 'DM Mono', monospace;
    font-size: 0.68rem;
    color: var(--ink-muted);
    cursor: pointer;
    background: none;
    border: 1px solid var(--border);
    padding: 0.2rem 0.5rem;
    border-radius: 0.25rem;
    transition: color 0.2s, border-color 0.2s;
    color: inherit;
  }
  .code-copy:hover { color: var(--wheat); border-color: rgba(232,201,106,0.3); }

  pre {
    padding: 1rem 1.2rem;
    font-family: 'DM Mono', monospace;
    font-size: 0.83rem;
    line-height: 1.7;
    overflow-x: auto;
    color: var(--ink-muted);
  }

  pre .cmd  { color: var(--wheat-light); }
  pre .arg  { color: var(--green-light); }
  pre .cmt  { color: var(--soil-soft); }
  pre .str  { color: #e8a87c; }

  /* ── STEP LIST ── */
  .step-list { display: flex; flex-direction: column; gap: 1rem; }

  .step {
    display: flex;
    gap: 1.2rem;
    align-items: flex-start;
    background: var(--surface-raised);
    border: 1px solid var(--border);
    border-radius: 0.75rem;
    padding: 1.2rem 1.5rem;
    transition: all 0.25s;
  }
  .step:hover { border-color: rgba(232,201,106,0.3); }

  .step-num {
    font-family: 'Syne', sans-serif;
    font-size: 1.2rem;
    font-weight: 800;
    color: var(--wheat);
    min-width: 2rem;
    line-height: 1.4;
    opacity: 0.6;
  }

  .step-content h3 {
    font-family: 'Syne', sans-serif;
    font-size: 0.95rem;
    font-weight: 700;
    color: var(--wheat-light);
    margin-bottom: 0.4rem;
  }
  .step-content p { font-size: 0.88rem; margin: 0; }

  /* ── METHOD PILLS ── */
  .method-grid {
    display: flex;
    flex-wrap: wrap;
    gap: 0.6rem;
    margin-top: 0.5rem;
  }

  .method-pill {
    font-family: 'DM Mono', monospace;
    font-size: 0.76rem;
    padding: 0.3rem 0.85rem;
    border-radius: 2rem;
    background: rgba(74,124,89,0.12);
    border: 1px solid rgba(74,124,89,0.25);
    color: var(--green-light);
    letter-spacing: 0.03em;
  }

  .method-pill.blue {
    background: rgba(41,128,185,0.12);
    border-color: rgba(41,128,185,0.25);
    color: #5dade2;
  }

  .method-pill.orange {
    background: rgba(232,201,106,0.1);
    border-color: rgba(232,201,106,0.25);
    color: var(--wheat);
  }

  /* ── OUTPUT CARDS ── */
  .output-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
    gap: 1rem;
  }

  .output-card {
    background: var(--surface-raised);
    border: 1px solid var(--border);
    border-radius: 0.75rem;
    padding: 1.4rem;
    text-align: center;
    transition: all 0.25s;
  }
  .output-card:hover { border-color: rgba(232,201,106,0.35); transform: translateY(-3px); }

  .output-card .oc-icon { font-size: 2.2rem; margin-bottom: 0.6rem; display: block; }
  .output-card h3 {
    font-family: 'Syne', sans-serif;
    font-size: 0.92rem;
    font-weight: 700;
    color: var(--wheat-light);
    margin-bottom: 0.4rem;
  }
  .output-card p { font-size: 0.83rem; line-height: 1.55; margin: 0; }

  /* ── PLACEHOLDER FIGURE ── */
  .fig-placeholder {
    background: linear-gradient(135deg, rgba(232,201,106,0.04), rgba(74,124,89,0.04));
    border: 2px dashed rgba(232,201,106,0.2);
    border-radius: 0.75rem;
    padding: 3rem 2rem;
    text-align: center;
    margin: 1rem 0;
  }
  .fig-placeholder .fp-icon { font-size: 2rem; opacity: 0.5; margin-bottom: 0.5rem; display: block; }
  .fig-placeholder p { font-family: 'DM Mono', monospace; font-size: 0.78rem; color: var(--soil-soft); margin: 0; }

  /* ── CONTRIBUTE / LICENSE ── */
  .info-pair { display: grid; grid-template-columns: 1fr 1fr; gap: 1rem; }
  @media (max-width: 600px) { .info-pair { grid-template-columns: 1fr; } }

  /* ── FOOTER ── */
  footer {
    text-align: center;
    padding: 2rem;
    border-top: 1px solid var(--border);
    font-family: 'DM Mono', monospace;
    font-size: 0.75rem;
    color: var(--soil-soft);
    letter-spacing: 0.05em;
    position: relative;
    z-index: 1;
  }

  /* ── DIVIDER ── */
  hr { border: none; border-top: 1px solid var(--border); margin: 2.5rem 0; }

  /* ── RESPONSIVE ── */
  @media (max-width: 640px) {
    .hero { padding: 3rem 1.2rem; min-height: auto; padding-top: 5rem; }
    main { padding: 0 1rem 4rem; }
    .feature-grid { grid-template-columns: 1fr; }
    .code-block pre { font-size: 0.76rem; }
    .badge-row { gap: 0.4rem; }
  }

  /* ── DETAIL/SUMMARY ── */
  details { background: var(--surface-raised); border: 1px solid var(--border); border-radius: 0.6rem; overflow: hidden; }
  summary {
    padding: 1rem 1.4rem;
    font-family: 'Syne', sans-serif;
    font-size: 0.9rem;
    font-weight: 700;
    color: var(--wheat-light);
    cursor: pointer;
    list-style: none;
    display: flex;
    align-items: center;
    gap: 0.6rem;
    user-select: none;
    transition: background 0.2s;
  }
  summary:hover { background: rgba(232,201,106,0.05); }
  summary::before { content: '▶'; font-size: 0.6rem; color: var(--wheat); transition: transform 0.2s; }
  details[open] summary::before { transform: rotate(90deg); }
  details > *:not(summary) { padding: 0 1.4rem 1.2rem; }

  /* scroll-reveal */
  .reveal { opacity: 0; transform: translateY(24px); transition: opacity 0.55s ease, transform 0.55s ease; }
  .reveal.visible { opacity: 1; transform: none; }
</style>
</head>
<body>

<!-- ═══ HERO ═══ -->
<header class="hero">
  <div class="hero-grain"></div>
  <div class="field-lines"></div>

  <div class="hero-badge">Research Project · ML + Econometrics</div>

  <h1>
    <span class="accent">🌾 Wheat Flour</span><br>
    <span class="dim">Price Forecasting</span><br>
    <span class="accent">Bangladesh</span>
  </h1>

  <p class="hero-sub">
    A machine learning and econometric framework integrating predictive modeling with rigorous structural break analysis to forecast Bangladesh's regional wheat flour prices through 2030.
  </p>

  <div class="badge-row">
    <span class="badge badge-python">🐍 Python 3.12+</span>
    <span class="badge badge-xgboost">⚡ XGBoost Optimized</span>
    <span class="badge badge-jupyter">📓 Jupyter Interactive</span>
    <span class="badge badge-mit">✅ MIT License</span>
  </div>

  <div class="hero-cta">
    <a class="btn btn-primary" href="#overview">Explore Project</a>
    <a class="btn btn-secondary" href="#installation">Quick Start →</a>
  </div>
</header>

<!-- ═══ MAIN CONTENT ═══ -->
<main>

  <!-- OVERVIEW -->
  <div class="section-header reveal" id="overview">
    <div class="section-icon">📖</div>
    <h2>Project Overview</h2>
    <div class="section-line"></div>
  </div>

  <div class="card reveal">
    <p>In the face of global supply chain disruptions, currency fluctuations, and domestic inflation, <strong>accurate agricultural commodity forecasting</strong> is critical for food security, policy-making, and economic stability. This project moves beyond standard time-series analysis by seamlessly integrating rigorous econometric principles with advanced predictive modeling.</p>
  </div>

  <div class="feature-grid reveal">
    <div class="feature-card">
      <span class="fi">📐</span>
      <h3>Rigorous Econometrics</h3>
      <p>Formal structural break detection using PELT, Binary Segmentation, Window-based, and Dynamic Programming algorithms via the <em>ruptures</em> library.</p>
    </div>
    <div class="feature-card">
      <span class="fi">🔧</span>
      <h3>Advanced Feature Engineering</h3>
      <p>Multi-period lags, rolling momentum statistics, and macroeconomic indicators — inflation, exchange rates, CPI food index — baked into every model.</p>
    </div>
    <div class="feature-card">
      <span class="fi">🤖</span>
      <h3>Optimized Machine Learning</h3>
      <p>XGBoost regressor fine-tuned through Bayesian Optimization via <em>optuna</em>, utilizing Time Series Cross-Validation to prevent data leakage.</p>
    </div>
    <div class="feature-card">
      <span class="fi">📅</span>
      <h3>Long-term Extrapolation</h3>
      <p>Dynamic, iterative forecasting horizons projecting regional wheat flour prices out to <strong>2030</strong> with ensemble confidence intervals.</p>
    </div>
  </div>

  <!-- MODEL PERFORMANCE -->
  <div class="section-header reveal">
    <div class="section-icon">📊</div>
    <h2>Model Performance</h2>
    <div class="section-line"></div>
  </div>

  <p class="reveal" style="margin-bottom:1rem;">The analytical pipeline was evaluated against multiple baselines. The Bayesian-optimized XGBoost model demonstrated <strong>exceptional predictive capability</strong> — an R² of 0.9996 with an RMSE of just 0.2193.</p>

  <div class="table-wrap reveal">
    <table>
      <thead>
        <tr>
          <th>Model Architecture</th>
          <th>Test RMSE</th>
          <th>Test R² Score</th>
          <th>CV Splits</th>
        </tr>
      </thead>
      <tbody>
        <tr class="row-highlight">
          <td>⭐ Optimized XGBoost <span class="metric-tag">Best</span></td>
          <td class="metric-good">0.2193</td>
          <td class="metric-good">0.9996</td>
          <td class="metric-neutral">5</td>
        </tr>
        <tr>
          <td>Random Forest</td>
          <td class="metric-neutral">31.25</td>
          <td class="metric-neutral">0.092</td>
          <td class="metric-neutral">5</td>
        </tr>
        <tr>
          <td>Ridge / Lasso Regression</td>
          <td class="metric-neutral">~0.47</td>
          <td class="metric-neutral">~0.006</td>
          <td class="metric-neutral">5</td>
        </tr>
      </tbody>
    </table>
  </div>

  <!-- REPO STRUCTURE -->
  <div class="section-header reveal">
    <div class="section-icon">📂</div>
    <h2>Repository Structure</h2>
    <div class="section-line"></div>
  </div>

  <div class="tree-block reveal">
<span class="t-root">wheat-flour-price-forecasting-bangladesh/</span>
├── <span class="t-dir">data/</span>
│   └── <span class="t-file">wheat_flour_price_bgd.csv</span>        <span class="t-comment"># Raw dataset (add your data here)</span>
├── <span class="t-dir">src/</span>
│   ├── <span class="t-file">data_processing.py</span>                <span class="t-comment"># Loading, cleaning & imputation</span>
│   ├── <span class="t-file">feature_engineering.py</span>            <span class="t-comment"># Lag, rolling & macro features</span>
│   ├── <span class="t-file">structural_break_detection.py</span>     <span class="t-comment"># PELT, Binseg, Window, Dynp</span>
│   ├── <span class="t-file">xgboost_training.py</span>               <span class="t-comment"># Optuna Bayesian optimization</span>
│   └── <span class="t-file">forecasting.py</span>                    <span class="t-comment"># Extrapolation & ensemble logic</span>
├── <span class="t-dir">notebooks/</span>
│   ├── <span class="t-file">EDA.ipynb</span>                          <span class="t-comment"># EDA & visualizations</span>
│   └── <span class="t-file">bangladesh-wheat-flour-forecast-complete-2030.ipynb</span>
├── <span class="t-dir">results/</span>
│   ├── <span class="t-dir">figures/</span>                           <span class="t-comment"># Auto-generated publication plots</span>
│   └── <span class="t-dir">tables/</span>                            <span class="t-comment"># Excel tables with metrics</span>
├── <span class="t-file">requirements.txt</span>                       <span class="t-comment"># Reproducibility dependencies</span>
└── <span class="t-file">README.md</span>                             <span class="t-comment"># Project documentation</span>
  </div>

  <!-- INSTALLATION -->
  <div class="section-header reveal" id="installation">
    <div class="section-icon">🚀</div>
    <h2>Installation &amp; Setup</h2>
    <div class="section-line"></div>
  </div>

  <p class="reveal">Follow these steps to replicate the research environment and run the pipeline locally.</p>

  <div class="step-list reveal">
    <div class="step">
      <div class="step-num">01</div>
      <div class="step-content">
        <h3>Clone the Repository</h3>
        <div class="code-block" style="margin-top:0.6rem;">
          <div class="code-header"><span class="code-lang">bash</span><button class="code-copy" onclick="copyCode(this)">copy</button></div>
          <pre><span class="cmd">git clone</span> <span class="str">https://github.com/YOUR-USERNAME/wheat-flour-price-forecasting-bangladesh.git</span>
<span class="cmd">cd</span> <span class="arg">wheat-flour-price-forecasting-bangladesh</span></pre>
        </div>
      </div>
    </div>

    <div class="step">
      <div class="step-num">02</div>
      <div class="step-content">
        <h3>Create a Virtual Environment <em style="font-size:0.8rem; color:var(--ink-muted)">(Recommended)</em></h3>
        <div class="code-block" style="margin-top:0.6rem;">
          <div class="code-header"><span class="code-lang">bash</span><button class="code-copy" onclick="copyCode(this)">copy</button></div>
          <pre><span class="cmd">python</span> <span class="arg">-m venv venv</span>
<span class="cmd">source</span> <span class="arg">venv/bin/activate</span>   <span class="cmt"># Windows: venv\Scripts\activate</span></pre>
        </div>
      </div>
    </div>

    <div class="step">
      <div class="step-num">03</div>
      <div class="step-content">
        <h3>Install Dependencies</h3>
        <div class="code-block" style="margin-top:0.6rem;">
          <div class="code-header"><span class="code-lang">bash</span><button class="code-copy" onclick="copyCode(this)">copy</button></div>
          <pre><span class="cmd">pip install</span> <span class="arg">-r requirements.txt</span></pre>
        </div>
      </div>
    </div>

    <div class="step">
      <div class="step-num">04</div>
      <div class="step-content">
        <h3>Add Your Dataset</h3>
        <p style="margin-top:0.3rem;">Place <em>wheat_flour_price_bgd.csv</em> inside the <code style="font-family:'DM Mono',monospace;color:var(--wheat);font-size:0.85em;">data/</code> directory at the project root before running any scripts.</p>
      </div>
    </div>
  </div>

  <!-- HOW TO RUN -->
  <div class="section-header reveal">
    <div class="section-icon">💻</div>
    <h2>How to Run</h2>
    <div class="section-line"></div>
  </div>

  <div class="code-group reveal">
    <div class="card" style="margin-bottom:0.5rem;">
      <h3 style="font-family:'Syne',sans-serif;font-size:1rem;font-weight:700;color:var(--wheat-light);margin-bottom:0.6rem;">Option A — Modular Pipeline</h3>
      <p style="font-size:0.88rem;">Execute the modularized Python scripts to generate results systematically:</p>
    </div>
    <div class="code-block">
      <div class="code-header"><span class="code-lang">bash</span><button class="code-copy" onclick="copyCode(this)">copy</button></div>
      <pre><span class="cmt"># 1. Process data and engineer features</span>
<span class="cmd">python</span> <span class="arg">src/data_processing.py</span>

<span class="cmt"># 2. Run structural break analysis (outputs saved to results/figures/)</span>
<span class="cmd">python</span> <span class="arg">src/structural_break_detection.py</span>

<span class="cmt"># 3. Train the Bayesian-optimized model</span>
<span class="cmd">python</span> <span class="arg">src/xgboost_training.py</span></pre>
    </div>
  </div>

  <div class="code-group reveal" style="margin-top:1rem;">
    <div class="card" style="margin-bottom:0.5rem;">
      <h3 style="font-family:'Syne',sans-serif;font-size:1rem;font-weight:700;color:var(--wheat-light);margin-bottom:0.6rem;">Option B — Interactive Notebook</h3>
      <p style="font-size:0.88rem;">For visual analysis, statistical testing, and exploratory data analysis:</p>
    </div>
    <div class="code-block">
      <div class="code-header"><span class="code-lang">bash</span><button class="code-copy" onclick="copyCode(this)">copy</button></div>
      <pre><span class="cmd">jupyter notebook</span> <span class="arg">notebooks/EDA.ipynb</span></pre>
    </div>
  </div>

  <!-- VISUALIZATIONS -->
  <div class="section-header reveal">
    <div class="section-icon">📈</div>
    <h2>Visualizations &amp; Outputs</h2>
    <div class="section-line"></div>
  </div>

  <p class="reveal" style="margin-bottom:1.2rem;">Once the pipeline runs, auto-generated publication-ready plots will populate <code style="font-family:'DM Mono',monospace;color:var(--wheat);font-size:0.85em;">results/figures/</code>. The three primary outputs are:</p>

  <div class="output-grid reveal">
    <div class="output-card">
      <span class="oc-icon">📉</span>
      <h3>Structural Break Analysis</h3>
      <p>PELT algorithm detecting macroeconomic regime shifts in national pricing history.</p>
      <div class="fig-placeholder" style="margin-top:0.8rem;padding:1.5rem;">
        <span class="fp-icon">🖼</span>
        <p>results/figures/structural_breaks.png</p>
      </div>
    </div>
    <div class="output-card">
      <span class="oc-icon">🔮</span>
      <h3>Forecast Trajectory to 2030</h3>
      <p>Optimized XGBoost extrapolation plotted against full historical data.</p>
      <div class="fig-placeholder" style="margin-top:0.8rem;padding:1.5rem;">
        <span class="fp-icon">🖼</span>
        <p>results/figures/forecast_trajectory.png</p>
      </div>
    </div>
    <div class="output-card">
      <span class="oc-icon">🎯</span>
      <h3>Feature Importance Matrix</h3>
      <p>Key economic and temporal drivers of wheat flour price variance in Bangladesh.</p>
      <div class="fig-placeholder" style="margin-top:0.8rem;padding:1.5rem;">
        <span class="fp-icon">🖼</span>
        <p>results/figures/feature_importance.png</p>
      </div>
    </div>
  </div>

  <!-- METHODOLOGY -->
  <div class="section-header reveal">
    <div class="section-icon">🔬</div>
    <h2>Methodology Details</h2>
    <div class="section-line"></div>
  </div>

  <div class="feature-grid reveal">
    <div class="feature-card">
      <span class="fi">📏</span>
      <h3>Stationarity Testing</h3>
      <p>Augmented Dickey-Fuller (ADF) and KPSS tests confirm time-series properties prior to modeling.</p>
      <div class="method-grid">
        <span class="method-pill blue">ADF Test</span>
        <span class="method-pill blue">KPSS Test</span>
      </div>
    </div>
    <div class="feature-card">
      <span class="fi">🔄</span>
      <h3>Cyclical Features</h3>
      <p>Sine and cosine transformations applied to months and quarters to capture rigid agricultural seasonality cycles.</p>
      <div class="method-grid">
        <span class="method-pill orange">sin(month)</span>
        <span class="method-pill orange">cos(quarter)</span>
      </div>
    </div>
    <div class="feature-card">
      <span class="fi">🩹</span>
      <h3>Imputation Strategy</h3>
      <p>Forward-fill and backward-fill applied dynamically at the administrative division level (<em>adm1_name</em>).</p>
      <div class="method-grid">
        <span class="method-pill">ffill</span>
        <span class="method-pill">bfill</span>
        <span class="method-pill">division-level</span>
      </div>
    </div>
    <div class="feature-card">
      <span class="fi">⚙️</span>
      <h3>Structural Break Algorithms</h3>
      <p>Four complementary detection algorithms ensure robust identification of macroeconomic regime shifts.</p>
      <div class="method-grid">
        <span class="method-pill blue">PELT</span>
        <span class="method-pill blue">Binseg</span>
        <span class="method-pill blue">Window</span>
        <span class="method-pill blue">Dynp</span>
      </div>
    </div>
  </div>

  <!-- CONTRIBUTING + LICENSE -->
  <div class="section-header reveal">
    <div class="section-icon">🤝</div>
    <h2>Contributing &amp; License</h2>
    <div class="section-line"></div>
  </div>

  <div class="info-pair reveal">
    <div class="card">
      <h3 style="font-family:'Syne',sans-serif;font-size:1rem;font-weight:700;color:var(--wheat-light);margin-bottom:0.6rem;">🤝 Contributing</h3>
      <p style="font-size:0.88rem;">This repository represents an ongoing academic and research effort. If you are an <strong>agricultural economist, data scientist, or researcher</strong> interested in South Asian commodity pricing, feel free to open an issue or submit a pull request.</p>
    </div>
    <div class="card">
      <h3 style="font-family:'Syne',sans-serif;font-size:1rem;font-weight:700;color:var(--wheat-light);margin-bottom:0.6rem;">📄 License</h3>
      <p style="font-size:0.88rem;">This project is licensed under the <strong>MIT License</strong>. See the <code style="font-family:'DM Mono',monospace;color:var(--wheat);font-size:0.85em;">LICENSE</code> file for full details.</p>
      <div class="method-grid" style="margin-top:0.75rem;">
        <span class="method-pill">MIT Licensed</span>
        <span class="method-pill">Open Source</span>
      </div>
    </div>
  </div>

</main>

<footer>
  🌾 Wheat Flour Price Forecasting — Bangladesh 2024–2030 &nbsp;·&nbsp; MIT License &nbsp;·&nbsp; Built with Python + XGBoost
</footer>

<script>
  // ── Copy Button ──
  function copyCode(btn) {
    const pre = btn.closest('.code-block').querySelector('pre');
    const text = pre.innerText;
    navigator.clipboard.writeText(text).then(() => {
      btn.textContent = 'copied!';
      btn.style.color = 'var(--green-light)';
      setTimeout(() => { btn.textContent = 'copy'; btn.style.color = ''; }, 1800);
    });
  }

  // ── Scroll Reveal ──
  const revealEls = document.querySelectorAll('.reveal');
  const io = new IntersectionObserver((entries) => {
    entries.forEach((e, i) => {
      if (e.isIntersecting) {
        e.target.style.transitionDelay = (i * 0.04) + 's';
        e.target.classList.add('visible');
        io.unobserve(e.target);
      }
    });
  }, { threshold: 0.08 });
  revealEls.forEach(el => io.observe(el));
</script>
</body>
</html>