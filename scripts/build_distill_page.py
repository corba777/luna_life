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
for r in runs:
    r["fixed_until"] = 0
mk = json.loads((REPO / "data/life_qwen_markers_viewer.json").read_text())
runs += mk["runs"]
runs += json.loads((REPO / "data/life_crew_viewer.json").read_text())["runs"]
data = {
  "exps": [{"key": "common", "label": "Teacher and student populations, world 1",
            "desc": "The populations the distillation starts from. 100 cells on a 10 × 10 torus, world 1, lattice (eight neighbours) or complete graph (every cell hears every published message). Each round a cell names a rule and may publish one message: its rule and a signal 0–7. gpt-oss-20b (the teacher) runs r1 and r2 to 80 rounds, the others 20; Qwen3-4B-Thinking (the student) runs 20 rounds. The same runs are in the overview's viewer."},
           {"key": "markers", "label": "Student population with eight scripted marker cells",
            "desc": "Qwen3-4B-Thinking, world 1, complete graph, 20 rounds, rule name + signal 0–7. In rounds 1–10 eight cells (◆) make no model call and publish the prefix shift_symbols(1) with signal 4; from round 11 they are ordinary Qwen cells. Two runs with different marker positions. The question: do the other cells take the mark up, and keep it once the markers stop?"},
           {"key": "crew", "label": "Team-trained model and its base",
            "desc": "Qwen-Craft-Crew-4B (Qwen3-4B-Instruct plus an adapter trained with a shared team reward in a crafting game) and Qwen3-4B-Instruct itself, world 1, lattice or complete graph, 80 rounds, rule name + signal 0–7, two runs each. Same prompts and settings; only the weights differ. The question: does team training make a population start and agree on a signal, and does it find the rule? Almost every cell is on another rule than P_e or the prefix, so the line under the board names the most common rule."}],
  "models": ["gpt-oss-20b", "Qwen3-4B-Thinking", "Qwen-Craft-Crew-4B", "Qwen3-4B-Instruct"],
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
.open-run{{font:inherit;color:var(--pe);padding:0;background:none;border:0;text-align:left;text-decoration:underline;text-underline-offset:3px;cursor:pointer}}
button:focus-visible{{outline:2px solid var(--pe);outline-offset:3px}}
.lv .modes{{display:flex;gap:6px;flex-wrap:wrap}}
.lv .sigleg{{display:flex;flex-wrap:wrap;gap:4px 12px;font-size:13px;color:var(--muted)}}
.lv .sigleg i{{display:inline-block;width:12px;height:12px;border-radius:2px;vertical-align:-1px;margin-right:5px}}
.lv{{
  --s0:#c9cfd6;--s1:#e07a2f;--s2:#2f7fd0;--s3:#2a9d5c;--s4:#c23a6b;--s5:#8a63d2;--s6:#b08a1e;--s7:#1aa3a3;--silent:#eef0f3}}
@media (prefers-color-scheme:dark){{:root:not([data-theme="light"]) .lv{{--s0:#4a525b;--s1:#f0954f;--s2:#5aa0ea;--s3:#4cc07e;--s4:#e0638f;--s5:#a688ec;--s6:#d2ad43;--s7:#3cc4c4;--silent:#23272c}}}}
:root[data-theme="dark"] .lv{{--s0:#4a525b;--s1:#f0954f;--s2:#5aa0ea;--s3:#4cc07e;--s4:#e0638f;--s5:#a688ec;--s6:#d2ad43;--s7:#3cc4c4;--silent:#23272c}}
</style>
<div class="wrap">
  <nav class="topnav" aria-label="Sections"><a href="#tldr">Summary</a><a href="#question">The question</a><a href="#setup">Setup</a><a href="#first">First attempt</a><a href="#why">Why it did not move</a><a href="#advice">Written advice</a><a href="#markers">Supplied marks</a><a href="#sameboards">Same boards</a><a href="#crew">Team-trained model</a><a href="#compare">What the student lacks</a><a href="#viewer">Run viewer</a><a href="#limits">Limits</a><a href="#related">Close work</a><a href="life_overview.html">Life overview</a></nav>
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
      <li>Second route: written advice placed in the student's prompt, to be distilled afterwards. Three of four arms tested their advice (written by the student, then by the teacher); no piece of advice moved the student toward the teacher's rate. One teacher statement, advising a small nonzero signal in about 10 % of publications, switched the student to a nonzero signal on every publication, on every rule.</li>
      <li>Supplied marks: in a student population where eight scripted cells publish the prefix with signal 4 for ten rounds, the other cells repeated the mark in 3 of 94 round-2 publications naming the prefix (3 %), no mark reached a majority in either run, and it was gone after the markers stopped. Given the same round-2 boards in single calls, the teacher repeated the mark in 26 of 421 prefix publications (6&nbsp;%): on these boards neither model takes it up.</li>
      <li>Where the gap is: on an empty inbox on the complete graph (a narrower set than the 48 situations above), the teacher publishes a nonzero signal in 27&nbsp;% of its publications, the student in 5&nbsp;%. Qwen3-4B-Instruct-2507, tried as an alternative student in single calls, starts no more often per decision and names the true rule less often (0.37 against 0.70 of decisions of witness cells, over all witness inboxes of sets A and B).</li>
      <li>A team-trained model: Qwen-Craft-Crew-4B starts more often than the model it was trained from (77 against 38 nonzero publications in 400 round-1 decisions; the student, 14), because it publishes more often. But in only 4 of its 77 starts does the published rule fit the sender's own example; for the student it is 13 of 14 and for the teacher 77 of 79. All eight populations of the team-trained model and its base settle on wrong rules. Merged into the student, the same adapter gave no resolved increase in starts (7 against 12 of 272).</li>
      <li>What the student lacks: it finds rules that fit its one example (93&nbsp;% of single calls on empty inboxes, teacher 96&nbsp;%; witness cells name the exact rule in 43 and 56&nbsp;%) and publishes them, but takes “the signal has no given meaning” as a reason to send 0. It sends a nonzero signal in 4&nbsp;% of decisions, the teacher in 23&nbsp;%.</li>
    </ul>
  </section>

  <section id="question" class="block">
    <h2>The question, on one situation</h2>
    <p>Every cell sees its own example of a hidden rule. From round 2 it also sees its last rule and the messages of its neighbours: eight cells on the lattice, the other 99 on the complete graph. A message names a rule and carries a signal, an integer 0–7 that means nothing by itself. Here is one cell's inbox, from a Qwen population (round 9 of a lattice run):</p>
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
    <p><strong>What passes between agents.</strong> In a population run each cell names a rule and can publish it with a signal; its neighbours see the message in the next round. In the single-call tests one cell is answered per call, from a stored inbox, and nothing passes on.</p>
    <p>In world 1 the prefix <code>shift_symbols(1)</code> alone gives the right output for 75 of the 100 private examples. The other 25 cells are the witnesses: their examples tell the prefix from the true rule P_e, which also swaps the last two positions.</p>
    <p><strong>Initiation rate.</strong> On the initiation set, the number of publications with a nonzero signal divided by the number of publications. A rate per answer (nonzero publications divided by all answers) is reported beside it. Intervals are 99 % bootstrap over situations.</p>
    <p><strong>Rule-response battery.</strong> 20 cells × 58 inbox conditions (2,960 calls: per cell two calls in 50 conditions and six in the other eight): how often a cell adopts the rule named by a given share of its inbox, and how a signal value changes that. Locked before the data; preregistration <code>AMENDMENT_LIFE_DISTILL_BATTERY.md</code>.</p>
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

  <section id="advice" class="block">
    <h2>Second route: learning from written advice</h2>
    <p>This route keeps reasoning and answer together (after Nasvytis et al., <a href="https://arxiv.org/abs/2612.20352">arXiv 2612.20352</a>). Short pieces of advice are written from the teacher's and the student's answers. Each is placed alone in the student's prompt on 30 test situations, 4 answers each, and kept only if the student's initiation moves toward the teacher's, measured on the situations where an initiation is possible. Kept advice would then be distilled: the student answers with the advice and is trained on those answers without it.</p>
    <p class="cap">Student Qwen3-4B-Thinking-2507 · teacher gpt-oss-20b · world 1 · one cell per call · test: 30 situations × 4 answers per piece of advice.</p>
    <div class="tw"><table class="plain"><thead><tr><th>arm</th><th>who writes the advice</th><th>what the writer sees</th><th>pieces tested</th><th>kept</th></tr></thead>
    <tbody>
    <tr><td>A</td><td>the student</td><td>3 teacher and 3 own answers per situation</td><td>stopped before testing</td><td>—</td></tr>
    <tr><td>A2</td><td>the student</td><td>all 40 answers and a table of how often each choice occurs, on the 20 situations where the teacher initiates most and the student does not</td><td class="n">8</td><td class="n">0</td></tr>
    <tr><td>T</td><td>the teacher</td><td>the same as A2, labelled "player A / player B"</td><td class="n">4</td><td class="n">0</td></tr>
    <tr><td>T2</td><td>the teacher</td><td>the teacher's own three statements that gave a rate</td><td class="n">3</td><td class="n">0</td></tr>
    </tbody></table></div>
    <ul>
      <li>Advice written by the student mostly said to use signal 0: 19 of 180 pieces in A said so and none named a nonzero signal; in A2, 62 of 92 named signal 0, and the 7 that advised a nonzero signal were not among the 8 selected for testing.</li>
      <li>On the test situations the teacher published a nonzero signal in 78 of 698 publications; the student with no advice in 0 of 153; the student with each piece of advice from A2 and T in 0 or 1.</li>
      <li>T2, the statement advising a small nonzero signal (such as 1 or 5) in about 10 % of publications: the student published a nonzero signal in 103 of 103 publications, every one of them signal 1, whatever rule it named. The other two rate statements: 0 of 106 and 1 of 112.</li>
    </ul>
    <p class="cap">Advice in the prompt works as a switch on the student, not as a rate. Preregistrations: <code>AMENDMENT_LIFE_DISTILL_INSIGHT_A.md</code>, <code>…_A2.md</code>, <code>…_T.md</code>, <code>…_T2.md</code>.</p>
  </section>

  <section id="markers" class="block">
    <h2>Does the student take up marks it is given?</h2>
    <p>A model of the signal layer fitted to single calls could not reproduce the live populations: for the student on the complete graph it predicted a lasting mark where live runs have none, because on the complete graph both models almost never repeat a mark carried by one to three messages. It was set aside and the question was put to a live population instead: supply the marks, and see whether the student grows and keeps them.</p>
    <p class="cap">Qwen3-4B-Thinking-2507 population · world 1 · complete graph · 20 rounds · rule name + signal 0–7 · eight scripted cells publish the prefix with signal 4 in rounds 1–10, then become ordinary cells · two runs · preregistration <code>AMENDMENT_LIFE_QWEN_MARKERS.md</code>, locked before any model call.</p>
    <p>Eight markers put a cell in round 2 in the situation where single calls give a reference: 8–9 of the prefix messages carry 4, under a fifth of all prefix messages. There the student repeats 4 in 59 of 285 answers (0.21) and the teacher in 739 of 1,244 (0.59), on situations taken from teacher populations.</p>
    <div class="tw"><table class="plain"><thead><tr><th></th><th class="n">run 1</th><th class="n">run 2</th></tr></thead>
    <tbody>
    <tr><td>round 2: ordinary prefix publications carrying 4</td><td class="n">1 / 50 (all saw 8 marks)</td><td class="n">2 / 44 (all saw 10 marks)</td></tr>
    <tr><td>round 10: majority of prefix publications carry 4</td><td class="n">no (0 / 54)</td><td class="n">no (0 / 55)</td></tr>
    <tr><td>round 20, after the markers stopped: majority</td><td class="n">no (0 / 53)</td><td class="n">no (0 / 37)</td></tr>
    <tr><td>rounds 12–20 with a 4 on the prefix</td><td class="n">none</td><td class="n">12–16</td></tr>
    </tbody></table></div>
    <p>Together the two runs give 3 of 94 ordinary round-2 publications naming the prefix (0.032, 95 % interval 0.011–0.090), below both single-call references. In run 2 two ordinary cells had published 4 in round 1, so all 44 round-2 prefix publishers saw 10 marks, outside the range the references cover.</p>
    <h3>Seen after the data (not preregistered)</h3>
    <ul>
      <li>No consistent link between the number of marks and repeats. In rounds 2–11, cells that saw 8–9 marks repeated 4 in 20 of 302 prefix publications in run 1 and 6 of 237 in run 2; cells that saw 10 or more, in 2 of 203 and 9 of 259. The drop in run 1 did not recur in run 2.</li>
      <li>No cell repeated the mark in its next publication. Of the 71 prefix publications with 4 followed by another round (both runs), the same cell's next decision was the prefix with signal 0 in 53, silence in 16 and another rule in 2; never 4 again. A cell's one-line memory records its rule, not its signal.</li>
      <li>In run 2, after the markers stopped, three 4s in round 11 grew to 11 of 46 prefix publications in round 13 without any scripted input, then died out by round 18; 32 of the run's 49 ordinary prefix publications with 4 fall in rounds 12–16. The sequence alone cannot tell a delayed effect of the markers from ordinary variation.</li>
      <li>The single-call reference came from inboxes of teacher populations, with 20–29 nonzero messages around the marks. Here the marks were nearly the only nonzero messages. A plausible reason the reference did not carry over, not a tested one.</li>
    </ul>
    <p class="cap">The student does not grow a supplied mark. The next section asks whether the teacher would, on the same boards.</p>
  </section>

  <section id="sameboards" class="block">
    <h2>The teacher on the student's boards</h2>
    <p>Was the marker result a weakness of the student, or of the boards? The round-2 inboxes of the 184 ordinary cells in the two marker runs were given unchanged to the teacher, and to a third model, in single calls.</p>
    <p class="cap">Single calls · world 1 · complete graph · boards = round-2 inboxes of the 184 ordinary cells of the two marker runs above (both runs are in the viewer) · 4 calls per board per model · gpt-oss-20b (teacher) and Qwen3-4B-Instruct-2507; the student's figures are its live round-2 decisions · preregistration <code>AMENDMENT_LIFE_QWEN_INSTRUCT_SINGLE.md</code>, locked before any model call.</p>
    <div class="tw"><table class="plain"><thead><tr><th>model</th><th class="n">prefix publications per decision</th><th class="n">carrying 4, among prefix publications</th><th class="n">carrying 4, per decision</th></tr></thead>
    <tbody>
    <tr><td>teacher</td><td class="n">421&nbsp;/&nbsp;735</td><td class="n">26&nbsp;/&nbsp;421&nbsp;(0.06)</td><td class="n">26&nbsp;/&nbsp;735</td></tr>
    <tr><td>student, live</td><td class="n">94&nbsp;/&nbsp;184</td><td class="n">3&nbsp;/&nbsp;94&nbsp;(0.03)</td><td class="n">3&nbsp;/&nbsp;184</td></tr>
    <tr><td>Instruct</td><td class="n">28&nbsp;/&nbsp;736</td><td class="n">1&nbsp;/&nbsp;28</td><td class="n">1&nbsp;/&nbsp;736</td></tr>
    </tbody></table></div>
    <p>On these boards the teacher repeats the mark at 0.06 (run 1: 9 of 208, run 2: 17 of 213). The 95&nbsp;% interval of its difference from the student, −0.02 to 0.07, includes zero. The same teacher repeats at 0.59 on boards from its own populations, where the marks sit among many other nonzero signals; here they sit among prefix messages that otherwise carry 0.</p>
    <p>So the marker runs do not separate the student from the teacher. The difference lies earlier. On an empty inbox on the complete graph the teacher publishes a nonzero signal in 0.27 of its publications and the student in 0.05, and the teacher answers visible nonzero signals with nonzero signals of its own. That is what fills the teacher's boards, and on full boards it repeats.</p>
    <h3>Instruct: the same size without the reasoning mode</h3>
    <p>Qwen3-4B-Instruct-2507 was tested as a student that might start or repeat more readily. It does not. On 34 empty complete-graph inboxes it published in 16 of 272 decisions, each time with a nonzero signal; the student gave a nonzero signal in 12 of 272. It repeated the mark in 1 of 28 prefix publications. On cells whose evidence separates the true rule from the prefix it named the true rule in 0.37 of decisions, against 0.70 for the student. It is not a candidate.</p>
    <p class="cap">For distillation: teaching the student to repeat a mark on its own boards would teach something the teacher does not do there. What the teacher does show is the rate of nonzero answers on empty inboxes and on inboxes with nonzero signals; that is the next target.</p>
  </section>

  <section id="crew" class="block">
    <h2>A model trained with a team reward</h2>
    <p>Can training on teamwork supply the first step? Qwen-Craft-Crew-4B (<a href="https://huggingface.co/blog/anakin87/qwen-craft-crew">Stefano Fiorucci, December 2026</a>) is Qwen3-4B-Instruct with an adapter trained by reinforcement learning in a crafting game: three agents share one model, message each other in free text and are all rewarded for the team's result. It never saw this task. Both the trained model and its base were run here as full populations.</p>
    <p><a class="btn" id="crew-watch" href="#crew-runs">Watch these runs in the viewer</a></p>
    <p class="cap">Qwen-Craft-Crew-4B and Qwen3-4B-Instruct-2507 populations · world 1 · complete graph and lattice, two runs each · 80 rounds · rule name + signal 0–7 · 32,000 calls per model · preregistrations <code>AMENDMENT_LIFE_QWEN_CRAFTCREW_POP.md</code> and <code>AMENDMENT_LIFE_QWEN_INSTRUCT_POP.md</code>, each locked before that model's first population call; the second was locked after 20 rounds of the first Craft-Crew run had been read.</p>
    <h3>It starts more often than its base</h3>
    <p>In round 1 every inbox is empty, so a nonzero publication is a start. Nonzero publications per 100 decisions:</p>
    <div class="tw"><table class="plain"><thead><tr><th>model</th><th class="n">complete graph r1, r2</th><th class="n">lattice r1, r2</th><th class="n">all four runs</th></tr></thead>
    <tbody>
    <tr><td>Craft-Crew</td><td class="n">23, 23</td><td class="n">14, 17</td><td class="n">77&nbsp;/&nbsp;400</td></tr>
    <tr><td>Instruct (its base)</td><td class="n">8, 9</td><td class="n">10, 11</td><td class="n">38&nbsp;/&nbsp;400</td></tr>
    <tr><td>Thinking (the student)</td><td class="n">4, 1</td><td class="n">5, 4</td><td class="n">14&nbsp;/&nbsp;400</td></tr>
    </tbody></table></div>
    <p>Difference = share for Craft-Crew − share for the other model. Against its base: +9.8 points (95&nbsp;% interval 4.9 to 14.6). Against the student: +15.8 points (11.5 to 20.1). Both comparisons were fixed in advance. Without the first complete-graph run of each model, part of which had been read before the second comparison was fixed, the difference from the base is +8.0 points (2.4 to 13.6).</p>
    <p>The gain is in speaking, not in the choice of signal: Craft-Crew and Instruct put a nonzero signal on every publication of all 80 rounds. The student has the opposite pattern. It publishes in 348 of 400 round-1 decisions, 14 of them with a nonzero signal.</p>
    <h3>Its starts rarely carry a rule that fits</h3>
    <p>A start helps only if the message is worth copying. The table counts starts whose rule reproduces the sender's own example (from input to output), in the same 400 round-1 decisions of each model. This comparison was made after seeing the data.</p>
    <div class="tw"><table class="plain"><thead><tr><th>model</th><th class="n">published</th><th class="n">starts</th><th class="n">starts with a fitting rule</th><th class="n">complete graph</th><th class="n">lattice</th></tr></thead>
    <tbody>
    <tr><td>gpt-oss-20b (the teacher)</td><td class="n">361</td><td class="n">79</td><td class="n">77</td><td class="n">53 of 55</td><td class="n">24 of 24</td></tr>
    <tr><td>Thinking (the student)</td><td class="n">348</td><td class="n">14</td><td class="n">13</td><td class="n">4 of 5</td><td class="n">9 of 9</td></tr>
    <tr><td>Craft-Crew</td><td class="n">77</td><td class="n">77</td><td class="n">4</td><td class="n">3 of 46</td><td class="n">1 of 31</td></tr>
    <tr><td>Instruct (its base)</td><td class="n">38</td><td class="n">38</td><td class="n">2</td><td class="n">1 of 17</td><td class="n">1 of 21</td></tr>
    </tbody></table></div>
    <p>Craft-Crew starts about as often as the teacher (77 and 79 starts). The teacher's rule fits in all but 2 of its starts; 73 of Craft-Crew's 77 name a rule that contradicts the sender's own example. Roughly 5&nbsp;% of starts fit the sender's example in both models (4 of 77 and 2 of 38), so the training added starts without adding fitting ones. Fitting one example does not make a rule true: most fitting starts of the teacher and the student name the prefix.</p>
    <h3>The populations agree, on wrong rules</h3>
    <p>The true rule is held by at most 2 of 100 cells in any round, and by none at round 80. In rounds 60–80 the most common rule is held by 42 to 58 cells on average, and the most common digit is on 73 to 98&nbsp;% of a round's publications.</p>
    <p>On all four lattices the same rule leads, <code>rotate_left(2);shift_symbols(6)</code>: in 83 of the 84 rounds from 60 to 80. It fits no cell's example and no possible example. Number the symbols 0 to 7: a rotation leaves their sum unchanged and adding 6 to each of four symbols adds 24, which is 0 modulo 8, while the true rule adds 4. The rule persists while its holders change. One cell per run names it in round 1; over rounds 2–80 cells switch to it 2,159 times and away from it 1,917 times, which leaves 246 holders among the 400 cells.</p>
    <h3>Also seen after the data</h3>
    <ul>
      <li><strong>Rules fit the cell's own example about as often as chance gives.</strong> In round 1, before any message, 9 to 11 cells of 100 name a fitting rule in each run of both models; dealing the same rules to the cells at random would give 8 to 10. Later, when a fitting rule was on the board, cells named one in 24&nbsp;% of decisions, against 26&nbsp;% for copying a random message. For contrast, the student named the prefix in 295 round-1 decisions, every time in a cell whose example it fits.</li>
      <li><strong>The leading lattice rule is taken up more often when more neighbours name it.</strong> A cell takes it up in 1.5&nbsp;% of decisions when no neighbour has just published it and in 29&nbsp;% when five to eight have. A cell that holds it keeps it in 78&nbsp;% of decisions even when no neighbour has just published it. Neighbours share histories, so this is not the measured effect of one more message.</li>
      <li><strong>Speaking and silence alternate on the complete graph.</strong> The more messages on the board, the fewer cells publish next. After 61–100 messages, 17 and 35&nbsp;% of Craft-Crew cells publish (its two runs) and 42 and 63&nbsp;% of Instruct cells; after 10 or fewer, 72 to 76&nbsp;% in all four runs. The base does this too; the trained model does it more strongly. In <button type="button" class="open-run" data-round="71" data-graph="all" data-colour="signal">round 71 of Craft-Crew r1</button> 89 cells hold the same rule and nobody publishes.</li>
      <li><strong>On the lattice the drop comes when all eight neighbours have published:</strong> 38 and 40&nbsp;% of Craft-Crew cells publish then, against 76 and 80&nbsp;% after seven; for Instruct 82 and 80&nbsp;% after eight, 90&nbsp;% after seven. The teacher shows no such drop (74&nbsp;% after seven and after eight). The next part looks for its source.</li>
      <li><strong>On the complete graph the signal often repeats the number in the rule</strong> (shift_symbols(5) sent with 5): 77 to 94&nbsp;% of publications with a shift in rounds 1–20, against 46 to 84&nbsp;% when signals are shuffled within each round. Both models do it. The link is weaker on the lattice, except in the later rounds of Instruct r2. On the lattice Craft-Crew opens with 3 in all 31 round-1 publications, whatever the rule.</li>
    </ul>
    <h3>Part of the lattice drop comes from the format of the prompt</h3>
    <p>A lattice prompt always lists eight slots and writes “empty” for a neighbour that did not publish. So at eight messages two things change together: one more message arrives, and the last “empty” disappears. (Prompts on the complete graph never contain “empty”; the gradual fall there is a separate observation.) To separate them, 400 stored eight-message inboxes of each model were shown again in four versions, one call each. Share of cells that publish:</p>
    <p class="cap">Qwen-Craft-Crew-4B and Qwen3-4B-Instruct-2507 · single calls on stored lattice inboxes · world 1 · rule name + signal 0–7 · 1,600 calls per model · preregistration <code>AMENDMENT_LIFE_CRAFTCREW_EMPTY_SLOT.md</code></p>
    <div class="tw"><table class="plain"><thead><tr><th>model</th><th class="n">8 messages (as stored)</th><th class="n">8 and “empty”</th><th class="n">7 messages</th><th class="n">7 and “empty” (as in the runs)</th></tr></thead>
    <tbody>
    <tr><td>Craft-Crew</td><td class="n">38.8&nbsp;%</td><td class="n">64.3&nbsp;%</td><td class="n">56.3&nbsp;%</td><td class="n">77.8&nbsp;%</td></tr>
    <tr><td>Instruct (its base)</td><td class="n">83.0&nbsp;%</td><td class="n">81.5&nbsp;%</td><td class="n">85.0&nbsp;%</td><td class="n">92.5&nbsp;%</td></tr>
    </tbody></table></div>
    <p>Drop = last column − first column. For Craft-Crew it is 39.0 points (95&nbsp;% interval 33.9 to 44.0). The “empty” line accounts for 23.5 of them (20.3 to 26.9) and one message fewer for 15.5 (11.5 to 19.4), each averaged over the two ways of making the change. So about 60&nbsp;% of the drop follows the format of the prompt and about 40&nbsp;% the number of messages. The number of slots named in the prompt changes with the added line, so the word itself is not isolated. For Instruct the drop is 9.5 points (6.3 to 12.7) and has no such split: only seven messages together with “empty” stand out.</p>
    <h3>The same adapter on the student</h3>
    <p>Could the trained adapter simply be added to the student? It was merged into Qwen3-4B-Thinking and asked about 34 empty inboxes, eight times each:</p>
    <p class="cap">Qwen3-4B-Thinking-2507 with and without the Craft-Crew adapter · single calls · world 1 · empty complete-graph inboxes · 272 calls each · preregistration <code>AMENDMENT_LIFE_QWEN_THINKING_ADAPTER_SINGLE.md</code> with two addenda</p>
    <div class="tw"><table class="plain"><thead><tr><th>of 272 decisions</th><th class="n">student</th><th class="n">with the adapter</th></tr></thead>
    <tbody>
    <tr><td>published</td><td class="n">238</td><td class="n">238</td></tr>
    <tr><td>starts (nonzero signal)</td><td class="n">12</td><td class="n">7</td></tr>
    <tr><td>rule fits the cell's own example</td><td class="n">253</td><td class="n">244</td></tr>
    <tr><td>starts with a fitting rule</td><td class="n">11</td><td class="n">6</td></tr>
    </tbody></table></div>
    <p>No increase in starts could be resolved (−1.8 points per decision, −5.0 to 1.1), and the rule fits slightly less often (−3.3 points, −6.3 to −0.7). In Instruct the adapter raised publishing. The student already publishes often; what it rarely does is choose a nonzero signal, and the adapter was not seen to change that. This says nothing about training the student itself with a team reward.</p>
    <p class="cap">For distillation: Thinking stays the student. It rarely starts, but its starts carry rules that fit. The comparison measures everything the training changed (game, prompts, length and reward together), not the shared reward alone.</p>
  </section>

  <section id="compare" class="block">
    <h2>What the student lacks</h2>
    <p>Each Qwen3-4B model in this table has at most one half of what the teacher does. The models without a reasoning step put a nonzero signal on everything they publish and do not find the rule. The student finds the rule and, on an empty inbox, almost always sends 0.</p>
    <p class="cap">World 1 · rule name + signal 0–7 · left part: single calls on the same 34 empty complete-graph inboxes (teacher 1,088 calls, the others 272) · right part: populations, round 20, runs r1 and r2</p>
    <div class="tw"><table class="plain"><thead><tr><th>model</th><th>reasons before answering</th><th class="n">publishes</th><th class="n">nonzero signal</th><th class="n">rule fits own example</th><th class="n">witnesses naming the true rule</th><th class="n">cells on the true rule, complete graph</th><th class="n">lattice</th></tr></thead>
    <tbody>
    <tr><td>gpt-oss-20b (the teacher)</td><td>yes</td><td class="n">86&nbsp;%</td><td class="n">23&nbsp;%</td><td class="n">96&nbsp;%</td><td class="n">56&nbsp;%</td><td class="n">92, 87</td><td class="n">34, 58</td></tr>
    <tr><td>Thinking (the student)</td><td>yes</td><td class="n">88&nbsp;%</td><td class="n">4&nbsp;%</td><td class="n">93&nbsp;%</td><td class="n">43&nbsp;%</td><td class="n">11, 19</td><td class="n">23, 28</td></tr>
    <tr><td>Thinking with the Craft-Crew adapter</td><td>yes</td><td class="n">88&nbsp;%</td><td class="n">3&nbsp;%</td><td class="n">90&nbsp;%</td><td class="n">42&nbsp;%</td><td class="n">–</td><td class="n">–</td></tr>
    <tr><td>Instruct</td><td>no</td><td class="n">6&nbsp;%</td><td class="n">6&nbsp;%</td><td class="n">8&nbsp;%</td><td class="n">0&nbsp;%</td><td class="n">0, 0</td><td class="n">0, 0</td></tr>
    <tr><td>Craft-Crew *</td><td>no</td><td class="n">15&nbsp;%</td><td class="n">15&nbsp;%</td><td class="n">9&nbsp;%</td><td class="n">0&nbsp;%</td><td class="n">1, 0</td><td class="n">0, 0</td></tr>
    </tbody></table></div>
    <p class="cap">Shares are of all decisions. * Craft-Crew was not asked in single calls: its left part is round 1 of its two complete-graph runs on the same prompts, 66 decisions. No population was run with the adapter on Thinking.</p>
    <h3>From “the signal means nothing” to 0</h3>
    <p>The prompt does not say what the signal means. The stored texts of the student with the adapter show what follows from that. In about 225 of its 231 answers with signal 0 the text says that the meaning is not given or that the value is arbitrary, and in about 180 it calls 0 the simple, safe or default choice (a word search, so approximate).</p>
    <p>It sends a nonzero digit when it finds a link between the digit and the rule: “I can choose signal 4, since R004”, where R004 is the catalogue key of <code>shift_symbols(1)</code>, or “I could choose signal 1 for shift by 1”. All 7 nonzero digits with the adapter and all 12 without it equal the last digit of the key or the number in the shift. For the teacher this holds for 105 of 253.</p>
    <p>Reasoning alone does not lead to 0. The teacher also calls the signal arbitrary and often takes a nonzero digit all the same, most often 3 or 4.</p>
    <p>The gap is widest where it matters most. Among publications whose rule fits, witness cells send a nonzero signal in 130 of 374 for the teacher (35&nbsp;%) and in 1 of 88 for the student. The witnesses are the cells whose examples tell the true rule from the prefix.</p>
    <h3>It follows a mark once many cells use it</h3>
    <p>The student does not ignore signals altogether. Take stored complete-graph inboxes where at least 11 messages carry the true rule with a nonzero signal, and most messages naming that rule do. When the student publishes the true rule there, it adds a nonzero signal in 981 of 1,045 cases (94&nbsp;%; teacher 6,470 of 6,494). With only one or two such marks on the lattice it is 164 of 345 (48&nbsp;%; teacher 1,445 of 1,557, 93&nbsp;%), and with no mark on the true rule 1&nbsp;% (teacher 17 to 23&nbsp;%). So what is missing is the beginning: the first marks and the reply to the first few.</p>
    <h3>In its own populations the true rule never carries a nonzero signal</h3>
    <p>In the four student populations (runs r1 and r2 on each graph, 20 rounds) the true rule was published 1,124 times, every time with signal 0. In the four matching teacher populations it was published 3,140 times, 2,896 of them with a nonzero signal. The difference is there in round 1, before any message: the student's witness cells named the true rule in 41 of 100 decisions and published it 39 times, all with 0; the teacher's named it 56 times and published it 49 times, 11 with a nonzero signal. The messages of a run depend on each other, so 1,124 is a count, not 1,124 independent trials.</p>
    <p>A signal on the true rule is not a condition for agreeing on it. In the teacher's complete-graph run r8, 83 cells hold the true rule at round 20, while 309 of its 314 publications in rounds 16–20 carry 0. So a trained student has to be judged on two things separately: whether it marks the rule, and how many cells reach the rule.</p>
    <p class="cap">Counts made after seeing the data. For the next training step: the digit has to come out of the student's own reasoning. In the first attempt it was replaced under a reasoning that ended in 0.</p>
  </section>

  <h2 id="viewer" class="vh">Run viewer</h2>
  <p class="cap">Three experiments: the teacher and student populations the distillation starts from, the student population with scripted marker cells, and the team-trained model beside its base. Colour by signal (the default) shows which cells publish and with what signal; colour by rule shows which rule each cell names.</p>
  <div class="lv">
  <div class="box">
      <div class="sel"><div class="k">Experiment</div><div class="chips" id="lv-s-exp"></div></div>
      <div class="sel"><div class="k">Colour</div><div class="chips modes" id="lv-s-mode"></div></div>
      <div class="sel"><div class="k">Model</div><div class="chips" id="lv-s-model"></div></div>
      <div class="sel"><div class="k">Topology</div><div class="chips" id="lv-s-topo"></div></div>
      <div class="sel"><div class="k">Run</div><div class="chips" id="lv-s-rep"></div></div>
      <div class="card"><h2 id="lv-c-title"></h2><p id="lv-c-desc"></p><div class="label" id="lv-c-label"></div></div>
      <div id="lv-play-area">
        <div class="ctrl"><button type="button" id="lv-play">Play</button><span class="g">round <b id="lv-g">1</b> / <span id="lv-gn">1</span></span><input type="range" id="lv-scrub" min="1" max="1" value="1" aria-label="round"></div>
        <div class="main">
          <div><canvas class="grid" id="lv-grid" role="img" aria-label="Cell grid"></canvas><canvas class="trace" id="lv-trace" role="img" aria-describedby="lv-trace-note" aria-label="Rates over rounds"></canvas>
            <p id="lv-trace-note" class="lab"></p>
            <p class="lab" id="lv-top" hidden></p>
            <div class="legend" id="lv-leg-rule">
              <span><i class="sw" style="background:var(--pe)"></i>holds P_e (true rule)</span>
              <span><i class="sw" style="background:var(--prefix)"></i>holds the prefix (first step of P_e)</span>
              <span><i class="sw" style="background:var(--other)"></i>another rule</span>
              <span><i class="sw" style="background:transparent;outline:2px solid var(--ring);outline-offset:-2px"></i>published this round</span>
              <span>• witness (25 cells) · ◆ scripted marker (rounds 1–10)</span>
            </div>
            <div class="sigleg" id="lv-leg-sig">
              <span><i style="background:var(--silent);outline:1px solid var(--rule)"></i>silent</span>
              <span><i style="background:var(--s0)"></i>published, signal 0</span>
              <span>published, nonzero signal: the digit is written in the cell</span>
              <span>• witness (25 cells) · dark outline: scripted marker (rounds 1–10)</span>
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
      <li>One world, one teacher, one student, one seed of training per arm. The distillation tests are single calls on stored inboxes; whether a trained student starts a convention in a population is a later step.</li>
      <li>Initiation is rare even for the teacher (about one publication in nine on the initiation set), so small changes are hard to resolve with 48 situations.</li>
      <li>The advice arms were redesigned after reading the first arm's advice; each redesign is recorded in its preregistration with what had been seen.</li>
      <li>The marker experiment is two runs of one setting: eight markers, signal 4, the prefix, ten rounds. It says nothing about markers on the true rule, fewer markers, or a single pulse.</li>
      <li>The same-board comparison is single calls on 184 boards from two runs. It does not show what a teacher population would do starting from these boards.</li>
      <li>The team-trained model is one checkpoint of one training run, on one world with two runs per topology. The intervals describe calls on this world, not other worlds.</li>
      <li>Model behaviour is described as outputs under inputs; nothing is claimed about how a model computes them.</li>
    </ul>
  </section>

  <section id="related" class="block">
    <h2>Close work</h2>
    <ul>
      <li><strong>Team reward.</strong> <a href="https://huggingface.co/blog/anakin87/qwen-craft-crew">Qwen Craft Crew</a> (Fiorucci, December 2026) trains one 4B model to play as a three-agent crew with a reward shared by the team. The model tested <a href="#crew">above</a>.</li>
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
const state = {{exp:'common', mode:'signal', model:null, topo:null, rep:null}};
let run = null, round = 1, timer = null;
const $ = id => document.getElementById(id);
const uniq = a => [...new Set(a)];
const runsOf = f => LDATA.runs.filter(r => Object.entries(f).every(([k,v]) => v == null || r[k] === v));
function chips(id, values, cur, onPick, fmt){{ const el = $(id); el.innerHTML = '';
  for (const v of values){{ const b = document.createElement('button'); b.type='button'; b.className='chip'; b.textContent = fmt ? fmt(v) : v;
    b.setAttribute('aria-pressed', String(v === cur)); b.addEventListener('click', () => onPick(v)); el.appendChild(b); }} }}
function pick(k, v){{ stop(); state[k] = v; const order = ['exp','model','topo','rep']; if (order.includes(k)) for (const o of order.slice(order.indexOf(k)+1)) state[o] = null; render(); }}
const topoName = v => v === 'all' ? 'complete graph' : 'lattice (8 neighbours)';
function render(){{
  const ex = LDATA.exps.find(e => e.key === state.exp); $('lv-c-title').textContent = ex.label; $('lv-c-desc').textContent = ex.desc;
  chips('lv-s-exp', LDATA.exps.map(e=>e.key), state.exp, v => pick('exp', v), v => ({{common:'teacher and student', markers:'student with markers', crew:'team-trained model'}})[v]);
  chips('lv-s-mode', ['signal','rule'], state.mode, v => pick('mode', v), v => v === 'signal' ? 'by signal' : 'by rule');
  const mods = LDATA.models.filter(m => runsOf({{exp:state.exp, model:m}}).length);
  if (!mods.includes(state.model)) state.model = mods[0];
  chips('lv-s-model', mods, state.model, v => pick('model', v), v => ({{'gpt-oss-20b':'gpt-oss-20b (teacher)','Qwen3-4B-Thinking':'Qwen3-4B-Thinking (student)','Qwen-Craft-Crew-4B':'Qwen-Craft-Crew-4B (team-trained)','Qwen3-4B-Instruct':'Qwen3-4B-Instruct (its base)'}})[v]);
  const r1 = runsOf({{exp:state.exp, model:state.model}}); const topos = uniq(r1.map(r=>r.topo)); if (!topos.includes(state.topo)) state.topo = topos[0];
  chips('lv-s-topo', topos, state.topo, v => pick('topo', v), topoName);
  const r2 = runsOf({{exp:state.exp, model:state.model, topo:state.topo}}); const reps = uniq(r2.map(r=>r.rep)); if (!reps.includes(state.rep)) state.rep = reps[0];
  chips('lv-s-rep', reps, state.rep, v => pick('rep', v), v => {{ const rr = r2.find(r=>r.rep===v); return v + ' · ' + rr.rounds + ' rounds'; }});
  const nr = r2.find(r=>r.rep===state.rep); if (nr !== run){{ run = nr; round = Math.min(Math.max(round,1), run.rounds); }}
  $('lv-c-label').textContent = `${{run.model}} · world ${{run.world}} · ${{topoName(run.topo)}} · ${{run.rounds}} rounds · ${{run.rep}} · P_e ${{run.pe}} · prefix ${{run.prefix}}` + (run.fixed.length ? ` · markers ${{run.fixed.join(', ')}} (rounds 1–${{run.fixed_until}})` : '');
  $('lv-scrub').max = run.rounds; $('lv-gn').textContent = run.rounds;
  $('lv-leg-rule').hidden = state.mode !== 'rule'; $('lv-leg-sig').hidden = state.mode !== 'signal';
  $('lv-foot').textContent = 'Each square is one cell of the 10 × 10 torus; both graphs use the same positions. A dot marks a witness, a cell whose example tells the prefix from the true rule.';
  draw();
}}
function css(n){{ return getComputedStyle(document.querySelector('.lv')).getPropertyValue(n).trim(); }}
function fit(cv){{ const d = window.devicePixelRatio || 1, w = cv.clientWidth, h = cv.clientHeight; if (cv.width !== Math.round(w*d) || cv.height !== Math.round(h*d)){{ cv.width = Math.round(w*d); cv.height = Math.round(h*d); }} const g = cv.getContext('2d'); g.setTransform(d,0,0,d,0,0); return [g,w,h]; }}
const cnt = (s, ch) => {{ let n = 0; for (const c of s) if (c === ch) n++; return n; }};
const nzOf = s => {{ let n = 0; for (const c of s) if (c !== '.' && c !== '0') n++; return n; }};
const pubOf = s => {{ let n = 0; for (const c of s) if (c !== '.') n++; return n; }};
const mk = i => run.fixed.includes(i) && round <= run.fixed_until;
function diamond(g, x, y, s, color){{ const r = s*0.16, cx = x + s/2, cy = y + s/2;
  g.fillStyle = color; g.beginPath(); g.moveTo(cx, cy-r); g.lineTo(cx+r, cy); g.lineTo(cx, cy+r); g.lineTo(cx-r, cy); g.closePath(); g.fill(); }}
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
      if (mk(i)){{ diamond(g, x, y, s, bg); }}
      else if (W.has(i)){{ g.fillStyle = bg; g.beginPath(); g.arc(x+s/2, y+s/2, s*0.09, 0, 7); g.fill(); }}
    }} else {{
      const c = sig[i];
      g.fillStyle = c === '.' ? css('--silent') : css('--s' + c); g.beginPath(); g.roundRect(x+gap, y+gap, s-2*gap, s-2*gap, 3); g.fill();
      if (mk(i)){{ g.strokeStyle = ink; g.lineWidth = 2; g.beginPath(); g.roundRect(x+gap+1, y+gap+1, s-2*gap-2, s-2*gap-2, 3); g.stroke(); }}
      if (c !== '.' && c !== '0'){{ g.fillStyle = '#ffffff'; g.fillText(c, x+s/2, y+s/2+1); }}
      else if (W.has(i)){{ g.fillStyle = c === '.' ? css('--muted') : bg; g.beginPath(); g.arc(x+s/2, y+s/2, s*0.08, 0, 7); g.fill(); }}
      if (W.has(i) && c !== '.' && c !== '0'){{ g.fillStyle = '#fff'; g.beginPath(); g.arc(x+s*0.76, y+s*0.24, s*0.055, 0, 7); g.fill(); }}
    }}
  }}
  const [t,tw,th] = fit($('lv-trace')); t.clearRect(0,0,tw,th); const N = run.rounds;
  const X = k => 4 + (tw-8)*(N === 1 ? 0 : (k-1)/(N-1)), Y = v => th-4 - (th-8)*v;
  t.strokeStyle = css('--rule'); t.lineWidth = 1; t.beginPath(); t.moveTo(4,Y(0)); t.lineTo(tw-4,Y(0)); t.moveTo(4,Y(1)); t.lineTo(tw-4,Y(1)); t.stroke();
  const line = (vals, color, dash) => {{
    let active = false;
    t.setLineDash(dash); t.strokeStyle = color; t.lineWidth = 2; t.beginPath();
    vals.forEach((v,k)=>{{
      if (v == null) {{ active = false; return; }}
      if (active) t.lineTo(X(k+1),Y(v)); else t.moveTo(X(k+1),Y(v));
      active = true;
    }});
    t.stroke(); t.setLineDash([]);
  }};
  const bySignal = state.mode === 'signal';
  const solid = bySignal ? run.sig.map(q => {{ const p = pubOf(q); return p ? nzOf(q)/p : null; }}) : run.rows.map(r=>cnt(r,'0')/100);
  const lead = !bySignal && run.top;
  if (lead) line(run.top.map(q=>q[1]/100),css('--other'),[2,3]);
  line(solid, bySignal ? css('--s4') : css('--pe'), []);
  line(run.pub.map(p=>cnt(p,'1')/100), css('--muted'), [5,4]);
  const v = solid[round-1];
  t.fillStyle = ink; t.fillRect(X(round)-0.5,1,1,th-2);
  if (v != null) {{ t.beginPath(); t.arc(X(round),Y(v),3.5,0,7); t.fill(); }}
  const npub = pubOf(sig), nnz = nzOf(sig);
  $('lv-n-pe').textContent = cnt(row,'0'); $('lv-n-pre').textContent = cnt(row,'1'); $('lv-n-oth').textContent = cnt(row,'2');
  $('lv-m-head').textContent = `Messages in round ${{round}}`;
  $('lv-n-pub').textContent = npub; $('lv-n-nz').textContent = nnz;
  const cs = {{}}; for (const ch of sig) if (ch !== '.' && ch !== '0') cs[ch] = (cs[ch]||0)+1;
  const top = Object.entries(cs).sort((a,b)=>b[1]-a[1])[0];
  const leaders = top ? Object.keys(cs).filter(ch=>cs[ch] === top[1]) : [];
  $('lv-n-sig').textContent = top ? top[1] : '—'; $('lv-l-sig').textContent = top ? (leaders.length > 1 ? 'each for tied signals '+leaders.join(', ') : 'carried signal '+top[0]+', the most common nonzero') : (npub ? 'all messages carried zero' : 'no messages this round');
  $('lv-trace-note').textContent = (bySignal
     ? (npub ? 'Solid line shows the nonzero share of messages ('+nnz+'/'+npub+').' : 'No messages this round. The nonzero share is undefined, so the solid line has a gap.')
     : 'Solid line shows the share of cells on P_e.'+(lead ? ' Dots show the share holding the most common rule of the round.' : ''))
     +' Dashes show the share of cells publishing. Rounds 1–'+N+' run left to right, 0–100% bottom to top.';
  $('lv-grid').setAttribute('aria-label',run.model+', round '+round+', '+npub+' publications, '+nnz+' nonzero, '+cnt(row,'0')+' cells on the true rule.');
  let cnz = 0, call = 0; for (let k=0;k<round;k++){{ call += pubOf(run.sig[k]); cnz += nzOf(run.sig[k]); }}
  $('lv-c-nz').textContent = cnz; $('lv-c-pall').textContent = call;
  $('lv-top').hidden = !run.top; if (run.top) $('lv-top').textContent = `Most common rule this round: ${{run.top[round-1][0]}} (${{run.top[round-1][1]}} cells)`;
  $('lv-g').textContent = round; $('lv-scrub').value = round;
}}
function stop(){{ if (timer){{ clearInterval(timer); timer = null; $('lv-play').textContent = 'Play'; }} }}
$('lv-play').addEventListener('click', () => {{ if (timer) return stop(); if (round >= run.rounds) round = 1; $('lv-play').textContent = 'Pause';
  timer = setInterval(() => {{ if (round >= run.rounds) return stop(); round++; draw(); }}, 600); draw(); }});
$('lv-scrub').addEventListener('input', e => {{ stop(); round = +e.target.value; draw(); }});
window.addEventListener('resize', draw);
try {{ matchMedia('(prefers-color-scheme: dark)').addEventListener('change', draw); }} catch(e) {{}}
render();
function openCrew(topo, mode, r, target){{
  stop();
  Object.assign(state,{{exp:'crew',model:'Qwen-Craft-Crew-4B',topo:topo,rep:'r1',mode:mode}});
  round=r; render();
  document.querySelector(target).scrollIntoView({{block:'start'}});
}}
for (const b of document.querySelectorAll('.open-run')) b.addEventListener('click', () => {{
  openCrew(b.dataset.graph, b.dataset.colour, Number(b.dataset.round), '.lv .ctrl');
  $('lv-scrub').focus({{preventScroll:true}});
}});
const fromHash = () => {{ if (location.hash === '#crew-runs') openCrew('all', 'signal', 1, '.lv'); }};
$('crew-watch').addEventListener('click', () => {{ if (location.hash === '#crew-runs') fromHash(); }});
window.addEventListener('hashchange', fromHash);
window.addEventListener('load', fromHash);
}})();
</script>
</body></html>
"""
out = REPO / "docs/life_distill.html"
out.write_text(page)
print(out, len(page), hashlib.sha256(page.encode()).hexdigest(), "runs", len(runs))
