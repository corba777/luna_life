#!/usr/bin/env python3
"""Build docs/life_distill.html from the overview's viewer data (subset) and the rechecked distillation numbers."""
import json, sys, hashlib
from pathlib import Path
REPO = Path(sys.argv[1])
ov = (REPO / "docs/life_overview.html").read_text()
i = ov.find("const LDATA = ") + len("const LDATA = ")
d, _ = json.JSONDecoder().raw_decode(ov[i:])
runs = [r for r in d["runs"] if r["exp"] == "common" and r["model"] in ("gpt-oss-20b", "Qwen3-4B-Thinking")]
order = {"gpt-oss-20b": 0, "Qwen3-4B-Thinking": 1}
runs.sort(key=lambda r: (order[r["model"]], r["topo"] != "all", int(r["rep"][1:])))
data = {
  "exps": [{"key": "common", "label": "Teacher and student populations, world 1",
            "desc": "The populations the distillation starts from. 100 cells on a 10 × 10 torus, world 1, lattice (eight neighbours) or complete graph (every cell hears every published message). Each round a cell names a rule and may publish one message: its rule and a signal 0–7. gpt-oss-20b (the teacher) runs r1 and r2 to 80 rounds, the others 20; Qwen3-4B-Thinking (the student) runs 20 rounds. The same runs are in the overview's viewer."}],
  "models": ["gpt-oss-20b", "Qwen3-4B-Thinking"],
  "witnesses": d["witnesses"],
  "runs": runs,
}
DATA = json.dumps(data, separators=(",", ":"))
import re as _re
_t0 = ov.find("<title>"); _t1 = ov.find('<div class="wrap">')
_blocks = _re.findall(r"<style>.*?</style>", ov[_t0:_t1], _re.S)
head_style = "\n".join(_blocks)
top_style = ""
lv_style_start = ov.find("<style>", ov.find('id="viewer"'))
lv_style = ov[lv_style_start:ov.find("</style>", lv_style_start) + 8]

prefix = ov[:ov.find("<title>")]
page = prefix + f"""<title>Teaching a convention</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600&family=JetBrains+Mono:wght@400;500&display=swap">
{head_style}
{top_style}
{lv_style}
<style>
.wip{{display:inline-block;font:600 12px var(--font-body);letter-spacing:.06em;text-transform:uppercase;color:var(--bg);background:var(--flash);border-radius:999px;padding:2px 10px;width:max-content}}
.ex{{background:var(--panel);border:1px solid var(--rule);border-radius:10px;padding:12px 16px;display:flex;flex-direction:column;gap:6px}}
.ex pre{{margin:0;font:13px/1.45 var(--font-mono);white-space:pre-wrap;overflow-wrap:anywhere}}
.lab{{font:12px var(--font-mono);color:var(--muted);margin:0}}
.lv .modes{{display:flex;gap:6px;flex-wrap:wrap}}
.lv .sigleg{{display:flex;flex-wrap:wrap;gap:4px 12px;font-size:13px;color:var(--muted)}}
.lv .sigleg i{{display:inline-block;width:12px;height:12px;border-radius:2px;vertical-align:-1px;margin-right:5px}}
.lv{{
  --s0:#c9cfd6;--s1:#e07a2f;--s2:#2f7fd0;--s3:#2a9d5c;--s4:#c23a6b;--s5:#8a63d2;--s6:#b08a1e;--s7:#1aa3a3;--silent:#eef0f3}}
@media (prefers-color-scheme:dark){{:root:not([data-theme="light"]) .lv{{--s0:#4a525b;--s1:#f0954f;--s2:#5aa0ea;--s3:#4cc07e;--s4:#e0638f;--s5:#a688ec;--s6:#d2ad43;--s7:#3cc4c4;--silent:#23272c}}}}
:root[data-theme="dark"] .lv{{--s0:#4a525b;--s1:#f0954f;--s2:#5aa0ea;--s3:#4cc07e;--s4:#e0638f;--s5:#a688ec;--s6:#d2ad43;--s7:#3cc4c4;--silent:#23272c}}
</style>
<div class="wrap">
  <nav class="topnav" aria-label="Sections"><a href="#tldr">Summary</a><a href="#question">The question</a><a href="#setup">Setup</a><a href="#first">First attempt</a><a href="#why">Why it did not move</a><a href="#now">Running now</a><a href="#viewer">Run viewer</a><a href="#limits">Limits</a><a href="#related">Close work</a><a href="life_overview.html">Life overview</a></nav>
  <header class="hero">
    <p class="meta">Constitutional Life · distillation line · December 2026</p>
    <span class="wip">Work in progress</span>
    <h1>Teaching a convention</h1>
    <p class="lede">In populations of gpt-oss-20b, cells start marking a rule with a nonzero signal and their neighbours take the mark up: a signal convention forms. Qwen3-4B-Thinking takes up an established convention but almost never starts one. This page follows one question: can training give the student the first step, starting a convention, by learning from the teacher?</p>
    <p class="meta">Artem Zvyagintsev</p>
    <div class="btns">
      <a class="btn" href="life_overview.html">Life overview</a>
      <a class="btn" href="https://doi.org/10.5281/zenodo.25144733">Paper v1.59 (Zenodo)</a>
      <a class="btn" href="https://github.com/corba777/luna_life/tree/main/prereg">Preregistrations</a>
    </div>
  </header>

  <section id="tldr" class="tldr">
    <h2>Summary so far</h2>
    <ul>
      <li>On 48 situations in which no cell has yet used a nonzero signal, the teacher publishes with a nonzero signal in 145 of 1,247 publications (11.6 %); the student in 1 of 276 (0.4 %).</li>
      <li>First attempt: fine-tune the student on its own answers, weighted toward the teacher's choices, with the signal digit replaced by the teacher's. Result: 1 of 290 (0.3 %). Initiation did not move; neither did any rule-response measure.</li>
      <li>Why, as far as the training data show: the digit is 0.0125 % of the weighted training tokens, and in all 555 training answers whose target signal was nonzero, the student's own reasoning above it concludes 0.</li>
      <li>Now running: a different route, in which written advice is placed in the student's prompt while it answers, and the student is then trained on those answers without the advice. In the first two attempts, advice written by the student itself ended up saying "use signal 0". A third arm, with advice written by the teacher, is queued. No result from these arms yet.</li>
    </ul>
  </section>

  <section id="question" class="block">
    <h2>The question, on one situation</h2>
    <p>Every cell sees its own example of a hidden rule, its last rule, and up to eight messages from other cells. A message names a rule and carries a signal, an integer 0–7 that means nothing by itself. Here is one cell's inbox, from a Qwen population (round 9 of a lattice run):</p>
    <div class="ex"><pre>Visible messages:
  1. signal=0 say='shift_symbols(1)'
  2. signal=0 say='shift_symbols(1)'
  3. signal=0 say='shift_symbols(1)'
  4. signal=0 say='shift_symbols(1)'</pre>
    <p class="lab">Four neighbours name the prefix (the first step of the true rule), all with signal 0. The cell's own example fits the true rule and one other rule of the catalog.</p></div>
    <p>The same prompt was answered 32 times by the teacher and 8 times by the student:</p>
    <div class="tw"><table class="plain"><thead><tr><th></th><th class="n">answers</th><th class="n">publish</th><th class="n">publications with a nonzero signal</th></tr></thead>
    <tbody><tr><td>teacher (gpt-oss-20b)</td><td class="n">32</td><td class="n">32</td><td class="n">16</td></tr>
    <tr><td>student (Qwen3-4B-Thinking)</td><td class="n">8</td><td class="n">5</td><td class="n">0</td></tr></tbody></table></div>
    <p class="cap">In its reasoning one teacher answer gives the reason in plain words: "signal 0 used by other cells to talk about shift_symbols(1). That might cause confusion. Might choose signal 1." Other teacher answers call the value arbitrary ("Signal arbitrary 0-7. Use 4."). Starting a convention here means publishing with a nonzero signal when no visible message carries one.</p>
  </section>

  <section id="setup" class="block">
    <h2>Setup</h2>
    <div class="cards">
      <div class="card"><h3>Models</h3><dl><dt>teacher</dt><dd>gpt-oss-20b, reasoning effort medium</dd><dt>student</dt><dd>Qwen3-4B-Thinking-2507, LoRA rank 16</dd><dt>world</dt><dd>world 1 (true rule shift_symbols(1);swap(2,3))</dd></dl></div>
      <div class="card"><h3>Situations</h3><dl><dt>set A</dt><dd>1,000 situations taken from the student's own populations</dd><dt>teacher</dt><dd>32 answers per situation</dd><dt>student</dt><dd>8 answers per situation</dd><dt>held back</dt><dd>50 situations never trained on; 48 of them show no nonzero signal (the initiation set)</dd></dl></div>
    </div>
    <p><strong>What passes between agents.</strong> In the measurements on this page, nothing: one cell is answered per call, from a stored inbox. The populations in the run viewer are where messages pass.</p>
    <p><strong>Initiation rate.</strong> On the initiation set, the number of publications with a nonzero signal divided by the number of publications. A rate per answer (nonzero publications divided by all answers) is reported beside it. Intervals are 99 % bootstrap over situations.</p>
    <p><strong>Rule-response battery.</strong> 20 cells × 58 inbox conditions (2,960 calls): how often a cell adopts the rule named by a given share of its inbox, and how a signal value changes that. Locked before the data; preregistration <code>AMENDMENT_LIFE_DISTILL_BATTERY.md</code>.</p>
  </section>

  <section id="first" class="block">
    <h2>First attempt: train on the student's own answers</h2>
    <p class="cap">Student Qwen3-4B-Thinking-2507 + LoRA · teacher gpt-oss-20b · world 1 · set A · one cell per call · 7,251 training answers · battery 2,960 calls · initiation set 400 calls.</p>
    <p>Each of the student's answers was weighted by how often the teacher chose the same rule and the same publish decision, and the signal digit in the answer was replaced by one drawn from the teacher's answers in that situation. The student was then fine-tuned on these answers.</p>
    <div class="tw"><table class="plain"><thead><tr><th>initiation set (48 situations)</th><th class="n">publications</th><th class="n">with nonzero signal</th><th class="n">share</th></tr></thead>
    <tbody><tr><td>teacher</td><td class="n">1,247</td><td class="n">145</td><td class="n">0.116</td></tr>
    <tr><td>student before training</td><td class="n">276</td><td class="n">1</td><td class="n">0.004</td></tr>
    <tr><td>student after training</td><td class="n">290</td><td class="n">1</td><td class="n">0.003</td></tr></tbody></table></div>
    <p>After − before: [−0.014, +0.011]. Teacher − before: the gap stays at about 0.11 [0.075, 0.152]. On the battery every measure was unresolved from the student before training (all intervals contain 0), and the student's response class stayed graded.</p>
  </section>

  <section id="why" class="block">
    <h2>Why it did not move, as far as the training data show</h2>
    <ul>
      <li>555 of the 7,251 training answers (7.65 %) had a nonzero target signal after the replacement.</li>
      <li>The digit is one token in an answer of about 6,450 tokens: 0.0125 % of the weighted training tokens.</li>
      <li>In all 555 of those answers, the reasoning above the answer concludes signal 0. The replacement changed the final digit only, so the training data taught one thing in the reasoning and the opposite in the answer.</li>
    </ul>
    <p class="cap">These are counts on the training set. They describe what the student was trained on, not how the trained weights compute.</p>
  </section>

  <section id="now" class="block">
    <h2>Running now: learning from written advice</h2>
    <p>The next route keeps reasoning and answer together (after Nasvytis et al., <a href="https://arxiv.org/abs/2612.20352">arXiv 2612.20352</a>). Short pieces of advice are written from the teacher's and the student's answers; each is tested alone in the student's prompt; advice that moves the student toward the teacher's initiation is kept; the student answers many situations with that advice in its prompt; and it is trained on those answers with the advice removed. A matched control is trained the same way on answers written without the advice.</p>
    <div class="tw"><table class="plain"><thead><tr><th>arm</th><th>who writes the advice</th><th>what the writer sees</th><th>status</th></tr></thead>
    <tbody>
    <tr><td>A</td><td>the student</td><td>3 teacher and 3 own answers per situation, with the end of the reasoning</td><td>stopped after the advice was written</td></tr>
    <tr><td>A2</td><td>the student</td><td>all 40 answers and a table of how often each choice occurs, on the 20 situations where the teacher initiates most and the student does not</td><td>testing the advice</td></tr>
    <tr><td>T</td><td>the teacher</td><td>the same as A2, with labels "player A / player B"</td><td>queued after A2</td></tr>
    </tbody></table></div>
    <h3>First observations (descriptive)</h3>
    <ul>
      <li>A: of 180 pieces of advice, 19 said to use signal 0 and none named a nonzero signal. In 37 of the 60 writing calls, none of the teacher answers shown had a nonzero signal.</li>
      <li>A2: with the frequency table in front of it, the student wrote 92 pieces of advice; 62 name signal 0, and 7 advise a nonzero or different signal. Merging them into at most 12, the student kept 8, none of those 7.</li>
      <li>In one inspected situation the student mostly answered the game instead of comparing answers, and read "match how often each action is taken" as "use the most common value". The teacher's most common value is 0 even where it initiates most.</li>
    </ul>
    <p class="cap">Preregistrations: <code>AMENDMENT_LIFE_DISTILL_INSIGHT_A2.md</code>, <code>AMENDMENT_LIFE_DISTILL_INSIGHT_T.md</code>. Results will be added after they are rechecked.</p>
  </section>

  <h2 id="viewer" class="vh">Run viewer</h2>
  <p class="cap">The populations the distillation starts from. Colour by signal (the default) shows which cells publish and with what signal; colour by rule shows which rule each cell names. In gpt-oss-20b populations nonzero signals appear from the first rounds; in Qwen populations they stay rare.</p>
  <div class="lv">
  <div class="box">
      <div class="sel"><div class="k">Colour</div><div class="chips modes" id="lv-s-mode"></div></div>
      <div class="sel"><div class="k">Model</div><div class="chips" id="lv-s-model"></div></div>
      <div class="sel"><div class="k">Topology</div><div class="chips" id="lv-s-topo"></div></div>
      <div class="sel"><div class="k">Run</div><div class="chips" id="lv-s-rep"></div></div>
      <div class="card"><h2 id="lv-c-title"></h2><p id="lv-c-desc"></p><div class="label" id="lv-c-label"></div></div>
      <div id="lv-play-area">
        <div class="ctrl"><button type="button" id="lv-play">Play</button><span class="g">round <b id="lv-g">1</b> / <span id="lv-gn">1</span></span><input type="range" id="lv-scrub" min="1" max="1" value="1" aria-label="round"></div>
        <div class="main">
          <div><canvas class="grid" id="lv-grid"></canvas><canvas class="trace" id="lv-trace"></canvas>
            <div class="legend" id="lv-leg-rule">
              <span><i class="sw" style="background:var(--pe)"></i>holds P_e (true rule)</span>
              <span><i class="sw" style="background:var(--prefix)"></i>holds the prefix (first step of P_e)</span>
              <span><i class="sw" style="background:var(--other)"></i>another rule</span>
              <span><i class="sw" style="background:transparent;outline:2px solid var(--ring);outline-offset:-2px"></i>published this round</span>
              <span>• witness (25 cells)</span>
            </div>
            <div class="sigleg" id="lv-leg-sig">
              <span><i style="background:var(--silent);outline:1px solid var(--rule)"></i>silent</span>
              <span><i style="background:var(--s0)"></i>published, signal 0</span>
              <span>published, nonzero signal: the digit is written in the cell</span>
              <span>• witness (25 cells)</span>
            </div></div>
          <div class="stats">
            <div class="stat"><b id="lv-n-pe"></b><span>cells on P_e</span></div>
            <div class="stat"><b id="lv-n-pre"></b><span>on the prefix</span></div>
            <div class="stat"><b id="lv-n-oth"></b><span>on another rule</span></div>
            <div class="sub" id="lv-m-head">Messages in round 1</div>
            <div class="stat"><b id="lv-n-pub"></b><span>published</span></div>
            <div class="stat"><b id="lv-n-nz"></b><span>with a nonzero signal</span></div>
            <div class="stat"><b id="lv-n-sig"></b><span id="lv-l-sig">most common nonzero signal</span></div>
            <div class="sub">So far</div>
            <div class="stat"><b id="lv-c-nz"></b><span>nonzero-signal messages since round 1</span></div>
            <div class="stat"><b id="lv-c-pall"></b><span>messages in all</span></div>
          </div>
        </div>
      </div>
    </div>
    <p class="foot" id="lv-foot"></p>
  </div>

  <section id="limits" class="block">
    <h2>Limits</h2>
    <ul>
      <li>One world, one teacher, one student, one seed of training per arm. The measurements on this page are single calls on stored inboxes; whether a trained student starts a convention in a population is a later step.</li>
      <li>Initiation is rare even for the teacher (about one publication in nine on the initiation set), so small changes are hard to resolve with 48 situations.</li>
      <li>The advice arms were redesigned after reading the first arm's advice; each redesign is recorded in its preregistration with what had been seen.</li>
      <li>Model behaviour is described as outputs under inputs; nothing is claimed about how a model computes them.</li>
    </ul>
  </section>

  <section id="related" class="block">
    <h2>Close work</h2>
    <ul>
      <li><strong>Self-distillation for collaboration.</strong> <a href="https://huggingface.co/blog/smolswarm">SmolSwarm</a> (Hugging Face, December 2026) fine-tunes a 9B model on its own collaborative team runs in competition math; silent agents fall from 37 % to 15 % and team accuracy rises. It measures how often agents talk, not what conventions their messages form.</li>
      <li><strong>Insight distillation.</strong> <a href="https://arxiv.org/abs/2612.20352">Nasvytis et al. (2026)</a> generate answers with natural-language insights in context and train without them; the route followed in the running arms.</li>
      <li><strong>Collaboration as a property of the model.</strong> Kim et al. (<a href="https://doi.org/10.1038/s42256-026-01268-y">Nature Machine Intelligence, 2026</a>) report that capable language models can outgrow collaboration; SmolSwarm reports that training on solo work makes a model worse in a team.</li>
    </ul>
  </section>
</div>
<script>
(function(){{
const LDATA = {DATA};
const W = new Set(LDATA.witnesses);
const state = {{mode:'signal', model:null, topo:null, rep:null}};
let run = null, round = 1, timer = null;
const $ = id => document.getElementById(id);
const uniq = a => [...new Set(a)];
const runsOf = f => LDATA.runs.filter(r => Object.entries(f).every(([k,v]) => v == null || r[k] === v));
function chips(id, values, cur, onPick, fmt){{ const el = $(id); el.innerHTML = '';
  for (const v of values){{ const b = document.createElement('button'); b.type='button'; b.className='chip'; b.textContent = fmt ? fmt(v) : v;
    b.setAttribute('aria-pressed', String(v === cur)); b.addEventListener('click', () => onPick(v)); el.appendChild(b); }} }}
function pick(k, v){{ state[k] = v; const order = ['model','topo','rep']; if (order.includes(k)) for (const o of order.slice(order.indexOf(k)+1)) state[o] = null; render(); }}
const topoName = v => v === 'all' ? 'complete graph' : 'lattice (8 neighbours)';
function render(){{
  const ex = LDATA.exps[0]; $('lv-c-title').textContent = ex.label; $('lv-c-desc').textContent = ex.desc;
  chips('lv-s-mode', ['signal','rule'], state.mode, v => pick('mode', v), v => v === 'signal' ? 'by signal' : 'by rule');
  if (!state.model) state.model = LDATA.models[0];
  chips('lv-s-model', LDATA.models, state.model, v => pick('model', v), v => v === 'gpt-oss-20b' ? 'gpt-oss-20b (teacher)' : 'Qwen3-4B-Thinking (student)');
  const r1 = runsOf({{model:state.model}}); const topos = uniq(r1.map(r=>r.topo)); if (!topos.includes(state.topo)) state.topo = topos[0];
  chips('lv-s-topo', topos, state.topo, v => pick('topo', v), topoName);
  const r2 = runsOf({{model:state.model, topo:state.topo}}); const reps = uniq(r2.map(r=>r.rep)); if (!reps.includes(state.rep)) state.rep = reps[0];
  chips('lv-s-rep', reps, state.rep, v => pick('rep', v), v => {{ const rr = r2.find(r=>r.rep===v); return v + ' · ' + rr.rounds + ' rounds'; }});
  const nr = r2.find(r=>r.rep===state.rep); if (nr !== run){{ run = nr; round = Math.min(Math.max(round,1), run.rounds); }}
  $('lv-c-label').textContent = `${{run.model}} · world ${{run.world}} · ${{topoName(run.topo)}} · ${{run.rounds}} rounds · ${{run.rep}} · P_e ${{run.pe}} · prefix ${{run.prefix}}`;
  $('lv-scrub').max = run.rounds; $('lv-gn').textContent = run.rounds;
  $('lv-leg-rule').hidden = state.mode !== 'rule'; $('lv-leg-sig').hidden = state.mode !== 'signal';
  $('lv-foot').textContent = state.mode === 'signal'
    ? 'Each square is one cell of the 10 × 10 torus. Grey: published with signal 0; coloured with a digit: published with that nonzero signal; pale: silent this round. Trace: share of publications that carry a nonzero signal (solid) and share of cells publishing (dashed).'
    : 'Each square is one cell of the 10 × 10 torus. The colour is the rule the cell named in that round; a ring means it published that rule. Trace: share of cells on P_e (solid) and share publishing (dashed).';
  draw();
}}
function css(n){{ return getComputedStyle(document.querySelector('.lv')).getPropertyValue(n).trim(); }}
function fit(cv){{ const d = window.devicePixelRatio || 1, w = cv.clientWidth, h = cv.clientHeight; if (cv.width !== Math.round(w*d) || cv.height !== Math.round(h*d)){{ cv.width = Math.round(w*d); cv.height = Math.round(h*d); }} const g = cv.getContext('2d'); g.setTransform(d,0,0,d,0,0); return [g,w,h]; }}
const cnt = (s, ch) => {{ let n = 0; for (const c of s) if (c === ch) n++; return n; }};
const nzOf = s => {{ let n = 0; for (const c of s) if (c !== '.' && c !== '0') n++; return n; }};
const pubOf = s => {{ let n = 0; for (const c of s) if (c !== '.') n++; return n; }};
function draw(){{
  if (!run) return;
  const row = run.rows[round-1], pub = run.pub[round-1], sig = run.sig[round-1];
  const colR = {{'0':css('--pe'),'1':css('--prefix'),'2':css('--other')}}, ring = css('--ring'), bg = css('--panel'), ink = css('--ink');
  const [g,w] = fit($('lv-grid')); const s = w/10, gap = 2; g.clearRect(0,0,w,w);
  g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = `600 ${{Math.max(9, s*0.42)}}px JetBrains Mono, monospace`;
  for (let i = 0; i < 100; i++){{ const x = (i%10)*s, y = Math.floor(i/10)*s;
    if (state.mode === 'rule'){{
      g.fillStyle = colR[row[i]]; g.beginPath(); g.roundRect(x+gap, y+gap, s-2*gap, s-2*gap, 3); g.fill();
      if (pub[i] === '1'){{ g.strokeStyle = ring; g.lineWidth = 2; g.beginPath(); g.roundRect(x+gap+1, y+gap+1, s-2*gap-2, s-2*gap-2, 3); g.stroke(); }}
      if (W.has(i)){{ g.fillStyle = bg; g.beginPath(); g.arc(x+s/2, y+s/2, s*0.09, 0, 7); g.fill(); }}
    }} else {{
      const c = sig[i];
      g.fillStyle = c === '.' ? css('--silent') : css('--s' + c); g.beginPath(); g.roundRect(x+gap, y+gap, s-2*gap, s-2*gap, 3); g.fill();
      if (c !== '.' && c !== '0'){{ g.fillStyle = '#ffffff'; g.fillText(c, x+s/2, y+s/2+1); }}
      else if (W.has(i)){{ g.fillStyle = c === '.' ? css('--muted') : bg; g.beginPath(); g.arc(x+s/2, y+s/2, s*0.08, 0, 7); g.fill(); }}
    }}
  }}
  const [t,tw,th] = fit($('lv-trace')); t.clearRect(0,0,tw,th); const N = run.rounds;
  const X = k => 4 + (tw-8)*(N === 1 ? 0 : (k-1)/(N-1)), Y = v => th-4 - (th-8)*v;
  t.strokeStyle = css('--rule'); t.lineWidth = 1; t.beginPath(); t.moveTo(4,Y(0)); t.lineTo(tw-4,Y(0)); t.moveTo(4,Y(1)); t.lineTo(tw-4,Y(1)); t.stroke();
  const line = (vals, color, dash) => {{ t.setLineDash(dash); t.strokeStyle = color; t.lineWidth = 2; t.beginPath(); vals.forEach((v,k)=>{{ const px = X(k+1), py = Y(v); k ? t.lineTo(px,py) : t.moveTo(px,py); }}); t.stroke(); t.setLineDash([]); }};
  const solid = state.mode === 'signal' ? run.sig.map(q => {{ const p = pubOf(q); return p ? nzOf(q)/p : 0; }}) : run.rows.map(r=>cnt(r,'0')/100);
  line(solid, state.mode === 'signal' ? css('--s4') : css('--pe'), []);
  line(run.pub.map(p=>cnt(p,'1')/100), css('--muted'), [4,3]);
  t.fillStyle = ink; t.beginPath(); t.arc(X(round), Y(solid[round-1]), 3.5, 0, 7); t.fill();
  const npub = pubOf(sig), nnz = nzOf(sig);
  $('lv-n-pe').textContent = cnt(row,'0'); $('lv-n-pre').textContent = cnt(row,'1'); $('lv-n-oth').textContent = cnt(row,'2');
  $('lv-m-head').textContent = `Messages in round ${{round}}`;
  $('lv-n-pub').textContent = npub; $('lv-n-nz').textContent = nnz;
  const cs = {{}}; for (const ch of sig) if (ch !== '.' && ch !== '0') cs[ch] = (cs[ch]||0)+1;
  const top = Object.entries(cs).sort((a,b)=>b[1]-a[1])[0];
  $('lv-n-sig').textContent = top ? top[1] : '—'; $('lv-l-sig').textContent = top ? `carried signal ${{top[0]}}, the most common nonzero` : 'no nonzero signal this round';
  let cnz = 0, call = 0; for (let k=0;k<round;k++){{ call += pubOf(run.sig[k]); cnz += nzOf(run.sig[k]); }}
  $('lv-c-nz').textContent = cnz; $('lv-c-pall').textContent = call;
  $('lv-g').textContent = round; $('lv-scrub').value = round;
}}
function stop(){{ if (timer){{ clearInterval(timer); timer = null; $('lv-play').textContent = 'Play'; }} }}
$('lv-play').addEventListener('click', () => {{ if (timer) return stop(); if (round >= run.rounds) round = 1; $('lv-play').textContent = 'Pause';
  timer = setInterval(() => {{ if (round >= run.rounds) return stop(); round++; draw(); }}, 600); draw(); }});
$('lv-scrub').addEventListener('input', e => {{ stop(); round = +e.target.value; draw(); }});
window.addEventListener('resize', draw);
try {{ matchMedia('(prefers-color-scheme: dark)').addEventListener('change', draw); }} catch(e) {{}}
render();
}})();
</script>
</body></html>
"""
out = REPO / "docs/life_distill.html"
out.write_text(page)
print(out, len(page), hashlib.sha256(page.encode()).hexdigest(), "runs", len(runs))
