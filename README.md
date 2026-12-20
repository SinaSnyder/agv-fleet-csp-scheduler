<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>README — Robotic Fleet Scheduling with CSP</title>
  <style>
    :root {
      --bg: #0b1120;
      --card: #111827;
      --card-2: #0f172a;
      --text: #e5e7eb;
      --muted: #94a3b8;
      --accent: #22d3ee;
      --accent-2: #38bdf8;
      --border: rgba(148, 163, 184, 0.2);
      --ok: #34d399;
    }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      font-family: "Inter", "Segoe UI", Tahoma, sans-serif;
      background: radial-gradient(circle at top left, rgba(34, 211, 238, 0.12), transparent 40%), var(--bg);
      color: var(--text);
      line-height: 1.75;
    }
    .container {
      max-width: 980px;
      margin: 32px auto;
      padding: 0 20px 48px;
    }
    .hero {
      background: linear-gradient(135deg, rgba(15, 23, 42, 0.95), rgba(30, 41, 59, 0.85));
      border: 1px solid var(--border);
      border-radius: 20px;
      overflow: hidden;
      box-shadow: 0 20px 50px rgba(0, 0, 0, 0.45);
    }
    .hero-img {
      width: 100%;
      max-height: 360px;
      object-fit: cover;
      display: block;
      border-bottom: 1px solid var(--border);
    }
    .hero-body {
      padding: 28px;
    }
    .badge {
      display: inline-block;
      background: rgba(34, 211, 238, 0.14);
      color: var(--accent);
      border: 1px solid rgba(34, 211, 238, 0.35);
      padding: 4px 12px;
      border-radius: 999px;
      font-size: 0.85rem;
      margin-bottom: 12px;
    }
    h1 {
      margin: 0 0 8px;
      font-size: 1.9rem;
      color: #f8fafc;
    }
    .subtitle {
      margin: 0;
      color: var(--muted);
    }
    .grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
      gap: 14px;
      margin: 24px 0;
    }
    .stat {
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 16px;
    }
    .stat .label { color: var(--muted); font-size: 0.85rem; }
    .stat .value { color: var(--accent); font-size: 1.15rem; font-weight: 700; margin-top: 4px; }
    section {
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: 16px;
      padding: 24px;
      margin-top: 20px;
    }
    h2 {
      margin: 0 0 14px;
      font-size: 1.3rem;
      color: var(--accent-2);
      border-bottom: 1px solid var(--border);
      padding-bottom: 8px;
    }
    ol.steps {
      padding-left: 20px;
      margin: 0;
    }
    ol.steps li {
      margin-bottom: 12px;
    }
    code, pre {
      font-family: Consolas, "Courier New", monospace;
      direction: ltr;
      text-align: left;
    }
    pre {
      background: var(--card-2);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 14px;
      overflow-x: auto;
      color: #e2e8f0;
      margin: 12px 0;
    }
    table {
      width: 100%;
      border-collapse: collapse;
      margin-top: 10px;
    }
    th, td {
      border: 1px solid var(--border);
      padding: 10px 12px;
      text-align: left;
    }
    th {
      background: rgba(34, 211, 238, 0.08);
      color: var(--accent);
    }
    .ok { color: var(--ok); font-weight: 700; }
    .footer {
      text-align: center;
      color: var(--muted);
      font-size: 0.9rem;
      margin-top: 28px;
    }
  </style>
</head>
<body>
  <div class="container">
    <div class="hero">
      <img class="hero-img" src="agv_csp_banner.png" alt="Schematic diagram of warehouse AGV scheduling and CSP constraint graph" />
      <div class="hero-body">
        <span class="badge">Shahid Beheshti University &bull; Fall 2026</span>
        <h1>Robotic Fleet Scheduling with CSP</h1>
        <p class="subtitle">Computer Assignment 2 &mdash; Artificial Intelligence and Expert Systems (Dr. Abdous)</p>
      </div>
    </div>

    <div class="grid">
      <div class="stat">
        <div class="label">Sample Status</div>
        <div class="value ok">solved</div>
      </div>
      <div class="stat">
        <div class="label">Algorithm</div>
        <div class="value">Backtracking + FC</div>
      </div>
      <div class="stat">
        <div class="label">Variable Heuristic</div>
        <div class="value">MRV + Degree</div>
      </div>
      <div class="stat">
        <div class="label">Value Heuristic</div>
        <div class="value">LCV</div>
      </div>
    </div>

    <section>
      <h2>Step-by-Step Execution &amp; Submission</h2>
      <ol class="steps">
        <li><strong>Save <code>solver.py</code>:</strong> Place the completed solver in <code>D:\Sbu\SBU\ai\AI_CHW2_Init\solver.py</code> without modifying function signatures.</li>
        <li><strong>Run the sample:</strong> Execute <code>python main.py sample.json</code> and verify <code>"status": "solved"</code>.</li>
        <li><strong>Inspect the Gantt chart:</strong> Run <code>python main.py sample.json --plot</code> and confirm no robot or station overlaps within the same time slot.</li>
        <li><strong>Run automated generator tests:</strong> Validate <code>solvable</code>, <code>unsolvable</code>, and empty-domain edge cases after node consistency.</li>
        <li><strong>Package for submission:</strong> Upload the requested files (typically <code>solver.py</code>, plus <code>README.html</code> and <code>agv_csp_banner.png</code> if documentation is requested).</li>
      </ol>
      <pre>cd D:\Sbu\SBU\ai\AI_CHW2_Init
python main.py sample.json
python main.py sample.json --plot</pre>
    </section>

    <section>
      <h2>Implemented Functions in <code>solver.py</code></h2>
      <table>
        <thead>
          <tr>
            <th>Function</th>
            <th>Role in CSP Solver</th>
          </tr>
        </thead>
        <tbody>
          <tr><td><code>build_csp</code></td><td>Input validation, domain creation, node consistency, and effective constraint graph</td></tr>
          <tr><td><code>select_unassigned_variable</code></td><td>MRV selection with Degree heuristic and original task order tie-breakers</td></tr>
          <tr><td><code>order_domain_values</code></td><td>LCV ordering preserving existing domain order on ties</td></tr>
          <tr><td><code>is_consistent</code></td><td>Binary conflict check against already assigned neighbors</td></tr>
          <tr><td><code>forward_checking</code></td><td>Prunes conflicting neighbor values with independent domain copies</td></tr>
          <tr><td><code>solve_csp</code></td><td>Backtracking search returning a complete assignment dict or <code>None</code></td></tr>
        </tbody>
      </table>
    </section>

    <div class="footer">Prepared for AI Computer Assignment 2 &mdash; Shahid Beheshti University</div>
  </div>
</body>
</html>