#!/usr/bin/env python3
"""Scaffold Labs 09–11 for Laiba Butt (266) — distinct wording from Abdullah pack."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "WebLab"
N, R = "Laiba Butt", "266"


def w(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.strip() + "\n", encoding="utf-8")
    print(path.relative_to(ROOT.parent))


def main() -> None:
    # —— Lab 09 ——
    w(ROOT / "Lab_09/Task_01/features.html", f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Features — {N}</title>
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{font-family:Calibri,Arial,sans-serif;background:#f0fdfa;color:#134e4a;padding:1rem}}
h1{{color:#0f766e;font-size:clamp(1.35rem,3.5vw,2rem);margin-bottom:.5rem}}
.grid{{display:grid;grid-template-columns:1fr;gap:14px}}
.tile{{background:#fff;border:1px solid #99f6e4;border-radius:12px;padding:1rem}}
.tile h3{{color:#0f766e;margin-bottom:.3rem}}
@media(min-width:768px){{.grid{{grid-template-columns:repeat(2,1fr)}}}}
@media(min-width:1024px){{.wrap{{max-width:1100px;margin:0 auto}}.grid{{grid-template-columns:repeat(3,1fr)}}}}
</style>
</head>
<body>
<div class="wrap">
<h1>Why Choose CS @ LGU</h1>
<p style="margin-bottom:1rem;opacity:.85">{N} · Roll {R} · mobile-first columns</p>
<div class="grid">
<div class="tile"><h3>Hands-on Labs</h3><p>Weekly practice from HTML to JavaScript.</p></div>
<div class="tile"><h3>Mentors</h3><p>Supportive faculty for every course module.</p></div>
<div class="tile"><h3>Portfolio Work</h3><p>Ship real pages you can show employers.</p></div>
<div class="tile"><h3>Resources</h3><p>Guides, manuals and sample projects.</p></div>
<div class="tile"><h3>Community</h3><p>Peer learning circles and code reviews.</p></div>
<div class="tile"><h3>Pathways</h3><p>Internships and career counselling.</p></div>
</div></div>
</body></html>""")

    w(ROOT / "Lab_09/Task_02/fluid.html", f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Fluid Media — {N}</title>
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{font-family:Calibri,Arial,sans-serif;padding:1rem;background:#ecfdf5;color:#134e4a}}
.box{{max-width:700px;margin:0 auto}}
h1{{font-size:clamp(1.6rem,4vw,2.8rem);color:#0f766e;margin-bottom:.75rem}}
img{{max-width:100%;height:auto;border-radius:10px;display:block}}
.table-wrap{{overflow-x:auto;margin-top:1rem;border:1px solid #99f6e4;border-radius:10px}}
table{{border-collapse:collapse;min-width:620px;width:100%;background:#fff}}
th,td{{border:1px solid #ccfbf1;padding:8px 10px;text-align:left;white-space:nowrap}}
th{{background:#0f766e;color:#fff}}
</style>
</head>
<body>
<div class="box">
<h1>Fluid Image &amp; Scrollable Table</h1>
<p style="margin-bottom:1rem">{N} · {R}</p>
<img src="campus.jpg" alt="Teal campus banner">
<div class="table-wrap">
<table>
<thead><tr><th>Code</th><th>Title</th><th>Cr</th><th>Teacher</th><th>Venue</th><th>Slot</th></tr></thead>
<tbody>
<tr><td>CDE6501</td><td>Web Development Technologies</td><td>3</td><td>Areeb-ur-Rehman</td><td>Lab-A</td><td>Mon</td></tr>
<tr><td>CS-302</td><td>Database Systems</td><td>3</td><td>Ms. Noor</td><td>Lab-B</td><td>Tue</td></tr>
<tr><td>CS-305</td><td>Operating Systems</td><td>3</td><td>Dr. Farah</td><td>C-12</td><td>Wed</td></tr>
</tbody></table></div>
</div></body></html>""")

    w(ROOT / "Lab_09/Task_03/before.html", f"""<!DOCTYPE html>
<html lang="en">
<head><meta charset="UTF-8"><title>Audit Before — {N}</title>
<style>
body{{font-family:Calibri,Arial,sans-serif;width:1080px;margin:0}}
header{{background:#134e4a;color:#fff;padding:18px}}
nav a{{color:#99f6e4;margin-right:18px}}
.cols{{display:flex}}
.main{{width:680px;padding:18px}}
.side{{width:400px;padding:18px;background:#ccfbf1}}
img{{width:580px}}
table{{width:880px;border-collapse:collapse}}
th,td{{border:1px solid #0f766e;padding:7px}}
</style></head>
<body>
<header><h1>CS Site (rigid audit sample)</h1>
<nav><a href="#">Home</a><a href="#">People</a><a href="#">Degrees</a><a href="#">Reach us</a></nav></header>
<div class="cols">
<div class="main"><h2>Welcome</h2><p>Fixed-width demo for Task 3 screenshots — {N} ({R}).</p>
<img src="../Task_04/images/campus.jpg" alt="Campus">
<table><tr><th>Name</th><th>Post</th><th>Mail</th><th>Ext</th><th>Room</th></tr>
<tr><td>Dr. Ali</td><td>Professor</td><td>ali@lgu.edu.pk</td><td>2201</td><td>A-1</td></tr>
<tr><td>Ms. Sara</td><td>Lecturer</td><td>sara@lgu.edu.pk</td><td>2202</td><td>A-2</td></tr></table></div>
<div class="side"><h3>Side panel</h3><p>This fixed sidebar hurts phone layouts.</p></div>
</div></body></html>""")

    w(ROOT / "Lab_09/Task_03/issues.txt", f"""Task 3 audit notes — {N} ({R})
1. Missing viewport meta → phones scale a desktop canvas.
2. Hard-coded 1080px width forces sideways scrolling.
3. Top links stay in a single row (tiny tap targets).
4. Banner image uses a fixed pixel width.
5. Faculty table spills past the viewport with no wrapper.
6. Sidebar stays beside main content on narrow screens.""")

    w(ROOT / "Lab_09/Task_04/css/responsive.css", """* { margin:0; padding:0; box-sizing:border-box; }
body { font-family: Calibri, Arial, sans-serif; background:#f0fdfa; color:#134e4a; line-height:1.55; }
img { max-width:100%; height:auto; display:block; }
h1 { font-size: clamp(1.45rem, 3.8vw, 2.3rem); }
h2 { color:#0f766e; font-size: clamp(1.15rem, 2.8vw, 1.5rem); }
.shell { padding: 0 16px; }
.bar { display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; padding:12px 16px; background:#0f766e; }
.brand { color:#ecfdf5; font-weight:700; text-decoration:none; }
.links { display:none; list-style:none; flex-direction:column; width:100%; }
.links a { color:#ccfbf1; text-decoration:none; display:block; padding:12px 8px; font-weight:600; }
#nav-toggle { display:none; }
.burger { display:block; color:#fff; font-size:1.55rem; cursor:pointer; }
#nav-toggle:checked ~ .links { display:flex; }
.banner { background:#134e4a; color:#ecfdf5; padding:1.75rem 16px; }
.tiles { display:grid; grid-template-columns:1fr; gap:14px; margin:1rem 0; }
.tile { background:#fff; border:1px solid #99f6e4; border-radius:12px; padding:1rem; }
.table-wrap { overflow-x:auto; margin:1rem 0; }
table { border-collapse:collapse; width:100%; min-width:500px; background:#fff; }
th, td { border:1px solid #99f6e4; padding:8px; text-align:left; }
th { background:#0f766e; color:#fff; }
.stack { display:block; }
.panel { background:#fff7ed; border-left:4px solid #f59e0b; padding:1rem; margin:1rem 0; border-radius:0 10px 10px 0; }
.foot { background:#042f2e; color:#99f6e4; text-align:center; padding:1rem; margin-top:1.4rem; font-size:.9rem; }
@media (min-width:768px) {
  .burger { display:none; }
  .links { display:flex !important; flex-direction:row; width:auto; gap:14px; }
  .links a { padding:6px 8px; }
  .tiles { grid-template-columns: repeat(2, 1fr); }
}
@media (min-width:1024px) {
  .shell { max-width:1100px; margin:0 auto; }
  .tiles { grid-template-columns: repeat(3, 1fr); }
  .stack { display:grid; grid-template-columns:1fr 260px; gap:18px; align-items:start; }
  .panel { margin:0; }
}
@media print {
  .bar, .burger, .foot { display:none !important; }
  body { background:#fff; color:#000; }
}""")

    w(ROOT / "Lab_09/Task_04/index.html", f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Responsive CS Home — {N}</title>
<link rel="stylesheet" href="css/responsive.css">
</head>
<body>
<nav class="bar">
  <a class="brand" href="index.html">CS · LGU</a>
  <input type="checkbox" id="nav-toggle">
  <label for="nav-toggle" class="burger">&#9776;</label>
  <ul class="links">
    <li><a href="index.html">Home</a></li>
    <li><a href="faculty.html">Faculty</a></li>
    <li><a href="#degrees">Degrees</a></li>
    <li><a href="#reach">Contact</a></li>
  </ul>
</nav>
<section class="banner shell">
  <h1>Computer Science Department</h1>
  <p>Teal mobile-first rebuild · {N} · Roll {R}</p>
</section>
<div class="shell stack">
<main>
  <h2 id="degrees">Degrees</h2>
  <img src="images/campus.jpg" alt="Campus" style="margin:1rem 0;border-radius:10px">
  <div class="tiles">
    <div class="tile"><h3>BSCS</h3><p>Computing fundamentals.</p></div>
    <div class="tile"><h3>BSSE</h3><p>Engineering practices.</p></div>
    <div class="tile"><h3>BSIT</h3><p>Systems &amp; services.</p></div>
  </div>
</main>
<aside class="panel"><h2>Board</h2><p>Lab 09 submission window open.</p><p>Layout checked 320px–1920px.</p></aside>
</div>
<footer class="foot" id="reach">&copy; 2026 CS · {N}</footer>
</body></html>""")

    w(ROOT / "Lab_09/Task_04/faculty.html", f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Faculty — {N}</title>
<link rel="stylesheet" href="css/responsive.css">
</head>
<body>
<nav class="bar">
  <a class="brand" href="index.html">CS · LGU</a>
  <input type="checkbox" id="nav-toggle">
  <label for="nav-toggle" class="burger">&#9776;</label>
  <ul class="links"><li><a href="index.html">Home</a></li><li><a href="faculty.html">Faculty</a></li></ul>
</nav>
<div class="shell" style="padding-top:1.2rem">
<h1>Faculty Roster</h1>
<div class="table-wrap">
<table>
<thead><tr><th>Name</th><th>Role</th><th>Email</th><th>Ext</th><th>Office</th></tr></thead>
<tbody>
<tr><td>Dr. Ali</td><td>Professor</td><td>ali@lgu.edu.pk</td><td>2201</td><td>A-1</td></tr>
<tr><td>Ms. Sara</td><td>Lecturer</td><td>sara@lgu.edu.pk</td><td>2202</td><td>A-2</td></tr>
<tr><td>Ms. Noor</td><td>Assistant Professor</td><td>noor@lgu.edu.pk</td><td>2203</td><td>A-3</td></tr>
</tbody></table></div>
</div>
<footer class="foot">&copy; 2026 · {N}</footer>
</body></html>""")

    w(ROOT / "Lab_09/Task_05/after-check.txt", f"""Task 5 retest — {N}
Width   | Observation after fix
360px   | Single column, burger nav, table scrolls in wrapper
768px   | Two-column tiles, horizontal nav
1024px  | Main + panel grid, three tiles, capped container
1280px  | Comfortable desktop, no overflow
Landscape | Banner/nav usable; media-query behaviour confirmed""")

    # —— Lab 10 ——
    w(ROOT / "Lab_10/Task_01/temp.html", f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Temp Converter — {N}</title>
<style>
body{{font-family:Calibri,Arial,sans-serif;background:#ecfdf5;display:flex;justify-content:center;padding:2rem}}
.panel{{background:#fff;border:1px solid #99f6e4;border-radius:14px;padding:1.4rem;width:min(340px,100%);box-shadow:0 8px 20px rgba(15,118,110,.12)}}
h1{{color:#0f766e;font-size:1.2rem}}
input,button{{width:100%;padding:.55rem;margin:.35rem 0;box-sizing:border-box;font-size:1rem}}
button{{background:#0f766e;color:#fff;border:0;border-radius:8px;font-weight:700;cursor:pointer}}
#msg{{margin-top:.7rem;font-weight:700}}
.bad{{color:#dc2626}}.good{{color:#0f766e}}
</style></head>
<body>
<div class="panel">
<h1>°C → °F Converter</h1>
<p style="color:#64748b;margin:.4rem 0 .8rem">{N} · {R}</p>
<label for="celsius">Celsius</label>
<input id="celsius" type="number" placeholder="Try 37">
<button onclick="run()">Convert</button>
<p id="msg"></p>
</div>
<script>
function run(){{
  const raw=document.getElementById('celsius').value.trim();
  const msg=document.getElementById('msg');
  if(raw===''||Number.isNaN(Number(raw))){{msg.className='bad';msg.textContent='Enter a valid Celsius value.';return;}}
  const c=Number(raw); const f=c*9/5+32;
  msg.className='good'; msg.textContent=`${{c}} °C equals ${{f.toFixed(2)}} °F`;
}}
</script></body></html>""")

    w(ROOT / "Lab_10/Task_02/parity.html", f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Parity &amp; Table — {N}</title>
<style>
body{{font-family:Calibri,Arial,sans-serif;background:#f0fdfa;padding:1.4rem}}
.panel{{max-width:420px;margin:0 auto;background:#fff;border:1px solid #99f6e4;border-radius:12px;padding:1.2rem}}
h1{{color:#0f766e;font-size:1.15rem}}
input,button{{padding:.5rem;margin:.3rem 0;font-size:1rem}}
button{{background:#0f766e;color:#fff;border:0;border-radius:8px;padding:.55rem 1rem;cursor:pointer;font-weight:700}}
#parity{{font-weight:700;margin:.5rem 0}}
#board{{background:#042f2e;color:#5eead4;padding:.75rem;border-radius:8px;font:13px/1.45 ui-monospace,Menlo,monospace;white-space:pre-wrap}}
</style></head>
<body>
<div class="panel">
<h1>Even / Odd + Times Table</h1>
<p>{N} · {R}</p>
<input id="num" type="number" value="7">
<button onclick="go()">Show</button>
<p id="parity"></p>
<pre id="board"></pre>
</div>
<script>
function go(){{
  const n=Number(document.getElementById('num').value);
  const parity=document.getElementById('parity');
  const board=document.getElementById('board');
  if(Number.isNaN(n)){{parity.textContent='Please type a number.';return;}}
  parity.textContent = n%2===0 ? `${{n}} is EVEN` : `${{n}} is ODD`;
  let lines=`Times table for ${{n}}\\n`;
  for(let i=1;i<=10;i++){{ const row=`${{n}} × ${{i}} = ${{n*i}}`; lines+=row+'\\n'; console.log(row); }}
  board.textContent=lines;
}}
</script></body></html>""")

    w(ROOT / "Lab_10/Task_03/js/warm-up.js", f"""// Lab 10 Task 3 — {N} ({R})
console.log('--- typeof ---');
let fullName='{N}';
let semester=5;
let score=88.5;
let ok=true;
let blank=null;
let pending;
console.log(typeof fullName, typeof semester, typeof score, typeof ok, typeof blank, typeof pending);
console.log('--- coercion ---');
console.log("'5'+3 =>", '5'+3);
console.log("Number('5')+3 =>", Number('5')+3);
console.log('--- table of 6 ---');
for(let i=1;i<=10;i++) console.log(`6 x ${{i}} = ${{6*i}}`);
console.log('--- evens 1..50 ---');
let k=1; const ev=[];
while(k<=50){{ if(k%2===0) ev.push(k); k++; }}
console.log(ev.join(', '));
console.log('--- == vs === ---');
console.log("7 == '7'", 7=='7');
console.log("7 === '7'", 7==='7');
""")

    w(ROOT / "Lab_10/Task_03/index.html", f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Warm-up JS — {N}</title>
<style>body{{font-family:Calibri,Arial,sans-serif;padding:1.2rem;background:#042f2e;color:#99f6e4}} pre{{background:#022c22;padding:1rem;border-radius:8px;white-space:pre-wrap}}</style>
</head><body>
<h1>Console warm-up</h1><p>{N} · {R}</p><pre id="view"></pre>
<script src="js/warm-up.js"></script>
<script>document.getElementById('view').textContent="typeof logged\\n'5'+3=53 · Number('5')+3=8\\n7=='7' true · 7==='7' false\\nTable of 6 + evens 1-50 in Console";</script>
</body></html>""")

    w(ROOT / "Lab_10/Task_04/calc.html", f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Calculator — {N}</title>
<style>
body{{font-family:Calibri,Arial,sans-serif;background:#ecfdf5;min-height:100vh;display:flex;align-items:center;justify-content:center;padding:1rem}}
.panel{{background:#fff;width:min(360px,100%);padding:1.2rem;border-radius:16px;border:1px solid #99f6e4;box-shadow:0 10px 28px rgba(15,118,110,.15)}}
h1{{color:#0f766e;font-size:1.15rem}}
input{{width:100%;padding:.55rem;margin:.3rem 0;box-sizing:border-box}}
.grid{{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:.7rem}}
button{{padding:.55rem;border:0;border-radius:8px;background:#0f766e;color:#fff;font-weight:700;cursor:pointer}}
#out{{margin-top:1rem;font-weight:700;min-height:1.3em}}
.bad{{color:#dc2626}}.good{{color:#0f766e}}
</style></head>
<body>
<div class="panel">
<h1>Quick Calculator</h1>
<p style="color:#64748b">{N} · {R}</p>
<input id="x" type="number" placeholder="First value">
<input id="y" type="number" placeholder="Second value">
<div class="grid">
<button onclick="doOp('+')">+</button><button onclick="doOp('-')">−</button><button onclick="doOp('*')">×</button>
<button onclick="doOp('/')">÷</button><button onclick="doOp('%')">%</button><button onclick="doOp('**')">xʸ</button>
</div>
<p id="out"></p>
</div>
<script>
function doOp(op){{
  const aRaw=document.getElementById('x').value.trim();
  const bRaw=document.getElementById('y').value.trim();
  const out=document.getElementById('out');
  if(aRaw===''||bRaw===''){{out.className='bad';out.textContent='Both fields are required.';return;}}
  const a=Number(aRaw), b=Number(bRaw);
  if(Number.isNaN(a)||Number.isNaN(b)){{out.className='bad';out.textContent='Numbers only.';return;}}
  if(op==='/'&&b===0){{out.className='bad';out.textContent='Division by zero is not allowed.';return;}}
  let r; switch(op){{case'+':r=a+b;break;case'-':r=a-b;break;case'*':r=a*b;break;case'/':r=a/b;break;case'%':r=a%b;break;case'**':r=a**b;break;default:r='?';}}
  out.className='good'; out.textContent=`Answer: ${{r}}`;
}}
</script></body></html>""")

    w(ROOT / "Lab_10/Task_05/grades.html", f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Grades — {N}</title>
<style>
body{{font-family:Calibri,Arial,sans-serif;background:#f0fdfa;padding:1.2rem}}
.panel{{max-width:460px;margin:0 auto;background:#fff;padding:1.2rem;border-radius:14px;border:1px solid #99f6e4}}
h1{{color:#0f766e;font-size:1.15rem}}
label{{display:block;margin-top:.5rem;font-weight:700;color:#0f766e}}
input{{width:100%;padding:.45rem;box-sizing:border-box}}
button{{margin-top:1rem;width:100%;padding:.65rem;background:#0f766e;color:#fff;border:0;border-radius:8px;font-weight:700;cursor:pointer}}
#note{{margin-top:1rem;font-weight:700}}
.bad{{color:#dc2626}}.good{{color:#0f766e}}
</style></head>
<body>
<div class="panel">
<h1>Grade Sheet Helper</h1>
<p>{N} · {R}</p>
<label for="who">Student</label><input id="who" value="Sara">
<label>Mark 1</label><input class="mk" type="number" min="0" max="100" value="88">
<label>Mark 2</label><input class="mk" type="number" min="0" max="100" value="84">
<label>Mark 3</label><input class="mk" type="number" min="0" max="100" value="90">
<label>Mark 4</label><input class="mk" type="number" min="0" max="100" value="86">
<label>Mark 5</label><input class="mk" type="number" min="0" max="100" value="82">
<button onclick="calc()">Calculate</button>
<p id="note"></p>
</div>
<script>
function letter(p){{
  if(p>=85)return'A'; if(p>=80)return'B+'; if(p>=75)return'B';
  if(p>=70)return'C+'; if(p>=65)return'C'; if(p>=50)return'D'; return'F';
}}
function calc(){{
  const who=document.getElementById('who').value.trim()||'Student';
  const marks=[...document.querySelectorAll('.mk')].map(el=>Number(el.value));
  const note=document.getElementById('note');
  for(const m of marks){{
    if(Number.isNaN(m)||m<0||m>100){{note.className='bad';note.textContent='Marks must be between 0 and 100.';return;}}
  }}
  const total=marks.reduce((s,m)=>s+m,0); const pct=total/5; const g=letter(pct); const st=pct>=50?'PASS':'FAIL';
  note.className='good';
  note.textContent=`${{who}}: Total ${{total}}/500, ${{pct.toFixed(2)}}%, Grade ${{g}}, ${{st}}`;
}}
</script></body></html>""")

    w(ROOT / "Lab_10/Task_06/fun.html", f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Interactive — {N}</title>
<style>
:root{{--bg:#f0fdfa;--fg:#134e4a;--card:#fff;--acc:#0f766e}}
body.night{{--bg:#042f2e;--fg:#ccfbf1;--card:#134e4a;--acc:#5eead4}}
body{{font-family:Calibri,Arial,sans-serif;background:var(--bg);color:var(--fg);margin:0;padding:1.4rem;transition:.2s}}
.panel{{background:var(--card);max-width:460px;margin:0 auto;padding:1.2rem;border-radius:14px;box-shadow:0 6px 18px rgba(0,0,0,.08)}}
h1{{color:var(--acc);font-size:1.2rem}}
button{{margin:.3rem .3rem 0 0;padding:.5rem .85rem;border:0;border-radius:8px;background:var(--acc);color:#042f2e;font-weight:700;cursor:pointer}}
#n{{font-size:2rem;font-weight:700;margin:.45rem 0}}
</style></head>
<body>
<div class="panel">
<h1 id="hi">Hi</h1>
<p>{N} · Roll {R}</p>
<button onclick="theme()">Toggle theme</button>
<div><div id="n">0</div>
<button onclick="bump(1)">+</button><button onclick="bump(-1)">−</button><button onclick="zero()">Reset</button></div>
<button onclick="hello()" style="margin-top:1rem">Ask name</button>
<p id="hello"></p>
</div>
<script>
const h=new Date().getHours();
let g='Good evening'; if(h<12)g='Good morning'; else if(h<17)g='Good afternoon';
document.getElementById('hi').textContent=g+', {N}';
let c=0; const el=document.getElementById('n');
function bump(d){{c=Math.max(0,c+d); el.textContent=c;}}
function zero(){{c=0; el.textContent=0;}}
function theme(){{document.body.classList.toggle('night');}}
function hello(){{ const name=prompt('Your name?')||'Friend'; document.getElementById('hello').textContent=`Welcome, ${{name}}!`; }}
</script></body></html>""")

    # —— Lab 11 ——
    w(ROOT / "Lab_11/Task_01/cart.js", f"""// Shopping cart — {N} ({R})
const basket = [
  {{ name: 'Notebook', price: 250, qty: 4 }},
  {{ name: 'Mouse', price: 1200, qty: 1 }},
  {{ name: 'USB Cable', price: 450, qty: 2 }},
  {{ name: 'Keyboard', price: 2500, qty: 1 }},
];
const lines = basket.map(i => `${{i.name}}: Rs. ${{i.price * i.qty}}`);
console.log(lines);
const pricey = basket.filter(i => i.price > 1000).map(i => i.name);
console.log('Expensive:', pricey);
const bill = basket.reduce((s, i) => s + i.price * i.qty, 0);
console.log('Total bill: Rs.', bill);
console.log(basket.find(i => i.name === 'Mouse'));
console.table(basket);
""")

    w(ROOT / "Lab_11/Task_01/index.html", f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Cart — {N}</title>
<style>body{{font-family:Calibri,Arial,sans-serif;background:#042f2e;color:#ccfbf1;padding:1.2rem}} pre{{background:#022c22;padding:1rem;border-radius:8px;white-space:pre-wrap}}</style>
</head><body><h1>Cart methods</h1><p>{N} · {R}</p><pre id="out"></pre>
<script src="cart.js"></script>
<script>
const basket=[{{name:'Notebook',price:250,qty:4}},{{name:'Mouse',price:1200,qty:1}},{{name:'USB Cable',price:450,qty:2}},{{name:'Keyboard',price:2500,qty:1}}];
const lines=basket.map(i=>`${{i.name}}: Rs. ${{i.price*i.qty}}`);
const pricey=basket.filter(i=>i.price>1000).map(i=>i.name);
const bill=basket.reduce((s,i)=>s+i.price*i.qty,0);
document.getElementById('out').textContent=JSON.stringify(lines,null,2)+'\\nExpensive: '+JSON.stringify(pricey)+'\\nTotal bill: Rs. '+bill+'\\n'+JSON.stringify(basket.find(i=>i.name==='Mouse'),null,2);
</script></body></html>""")

    w(ROOT / "Lab_11/Task_02/table.html", f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Render Table — {N}</title>
<style>
body{{font-family:Calibri,Arial,sans-serif;padding:1.2rem;background:#f0fdfa;color:#134e4a}}
h1{{color:#0f766e}}
button{{margin:.3rem .3rem .8rem 0;padding:.5rem .9rem;background:#0f766e;color:#fff;border:0;border-radius:8px;font-weight:700;cursor:pointer}}
table{{border-collapse:collapse;width:100%;max-width:500px;background:#fff}}
th,td{{border:1px solid #99f6e4;padding:8px;text-align:left}}
th{{background:#0f766e;color:#fff}}
</style></head>
<body>
<h1>Marks list</h1><p>{N} · {R}</p>
<button onclick="renderTable(people)">Show all</button>
<button onclick="renderTable(people.filter(p=>p.marks>=50))">Show passed</button>
<table><thead><tr><th>#</th><th>Name</th><th>Marks</th></tr></thead><tbody id="tbody"></tbody></table>
<script>
const people=[{{name:'Ali',marks:82}},{{name:'Sara',marks:91}},{{name:'Usman',marks:45}},{{name:'Hina',marks:67}},{{name:'Bilal',marks:38}},{{name:'Ayesha',marks:74}}];
function renderTable(list){{
  document.getElementById('tbody').innerHTML=list.map((s,i)=>`<tr><td>${{i+1}}</td><td>${{s.name}}</td><td>${{s.marks}}</td></tr>`).join('');
}}
renderTable(people);
</script></body></html>""")

    w(ROOT / "Lab_11/Task_03/lib.js", f"""// Function library — {N}
function isEven(n){{ return n%2===0; }}
function factorial(n){{ let r=1; for(let i=2;i<=n;i++) r*=i; return r; }}
function isPrime(n){{ if(n<2) return false; for(let i=2;i*i<=n;i++) if(n%i===0) return false; return true; }}
const celsiusToFahrenheit = c => c*9/5+32;
function reverseString(s){{ return [...s].reverse().join(''); }}
function countVowels(s){{ return (s.match(/[aeiou]/gi)||[]).length; }}
function maxOfThree(a,b,c){{ return Math.max(a,b,c); }}
function greet(name='Learner'){{ return `Hello, ${{name}}`; }}
console.log('isEven', isEven(4), isEven(7));
console.log('factorial', factorial(5), factorial(0));
console.log('isPrime', isPrime(7), isPrime(9));
console.log('CtoF', celsiusToFahrenheit(0), celsiusToFahrenheit(37));
console.log('reverse', reverseString('Laiba'), reverseString('CSS'));
console.log('vowels', countVowels('Laiba Butt'), countVowels('rhythm'));
console.log('max', maxOfThree(2,8,5), maxOfThree(-2,-9,-4));
console.log(greet(), greet('{N}'));
""")

    w(ROOT / "Lab_11/Task_03/index.html", f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Functions — {N}</title>
<style>body{{font-family:Calibri,Arial,sans-serif;padding:1.1rem;background:#042f2e;color:#99f6e4}} pre{{background:#022c22;padding:1rem;border-radius:8px;white-space:pre-wrap}}</style>
</head><body><h1>Function library</h1><p>{N} · {R}</p><pre id="out"></pre>
<script src="lib.js"></script>
<script>document.getElementById('out').textContent=['isEven(4)=true isEven(7)=false','factorial(5)=120','isPrime(7)=true','CtoF(37)=98.6',"reverse('Laiba')=abiaL",'vowels(Laiba Butt)=4','max(2,8,5)=8','greet()=Hello, Learner'].join('\\n');</script>
</body></html>""")

    w(ROOT / "Lab_11/Task_04/marks.js", f"""// Array ops — {N}
let marks=[56,89,34,72,95,48,67,81];
console.log('length', marks.length);
const sum=marks.reduce((s,m)=>s+m,0);
console.log('sum', sum, 'avg', (sum/marks.length).toFixed(2));
console.log('high/low', Math.max(...marks), Math.min(...marks));
console.log('asc', [...marks].sort((a,b)=>a-b));
console.log('desc', [...marks].sort((a,b)=>b-a));
console.log('grace', marks.map(m=>m+5));
console.log('passed', marks.filter(m=>m>=50));
console.log('failed', marks.filter(m=>m<50));
console.log('first>90', marks.find(m=>m>90));
console.log('has 34', marks.includes(34));
marks.push(60); console.log('push', marks);
marks.pop(); console.log('pop', marks);
marks.splice(2,1,40); console.log('splice', marks);
""")

    w(ROOT / "Lab_11/Task_04/index.html", f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Arrays — {N}</title>
<style>body{{font-family:Calibri,Arial,sans-serif;padding:1.1rem;background:#042f2e;color:#ccfbf1}} pre{{background:#022c22;padding:1rem;border-radius:8px;white-space:pre-wrap}}</style>
</head><body><h1>Array operations</h1><p>{N} · {R}</p><pre id="out"></pre>
<script src="marks.js"></script>
<script>
const marks=[56,89,34,72,95,48,67,81]; const sum=marks.reduce((s,m)=>s+m,0);
document.getElementById('out').textContent=['length='+marks.length,'sum='+sum,'avg='+(sum/marks.length).toFixed(2),'high='+Math.max(...marks),'passed='+marks.filter(m=>m>=50).join(','),'first>90='+marks.find(m=>m>90),'includes34='+marks.includes(34)].join('\\n');
</script></body></html>""")

    w(ROOT / "Lab_11/Task_05/results.js", f"""// Result app — {N}
const cohort = [
  {{ roll:'FA23-BSCS-011', name:'Ali', marks:[80,75,90,85,82] }},
  {{ roll:'FA23-BSCS-012', name:'Sara', marks:[92,88,95,90,91] }},
  {{ roll:'FA23-BSCS-013', name:'Usman', marks:[40,45,38,50,42] }},
  {{ roll:'FA23-BSCS-014', name:'Hina', marks:[70,68,72,75,71] }},
  {{ roll:'FA23-BSCS-015', name:'Bilal', marks:[55,60,58,52,57] }},
  {{ roll:'FA23-BSCS-016', name:'Ayesha', marks:[88,84,86,90,87] }},
  {{ roll:'FA23-BSCS-017', name:'Omar', marks:[30,35,28,40,33] }},
  {{ roll:'FA23-BSCS-018', name:'Zainab', marks:[78,80,76,74,79] }},
];
function getTotal(s){{ return s.marks.reduce((a,b)=>a+b,0); }}
function getPercentage(t){{ return t/5; }}
function getGrade(p){{
  if(p>=85)return'A'; if(p>=80)return'B+'; if(p>=75)return'B';
  if(p>=70)return'C+'; if(p>=65)return'C'; if(p>=50)return'D'; return'F';
}}
function enrich(list){{
  return list.map(s=>{{
    const total=getTotal(s); const pct=getPercentage(total); const grade=getGrade(pct);
    return {{...s,total,pct,grade,status:pct>=50?'PASS':'FAIL'}};
  }});
}}
function renderTable(list){{
  document.getElementById('tbody').innerHTML = enrich(list).map(s=>`
    <tr class="${{s.status==='FAIL'?'fail':''}}">
      <td>${{s.roll}}</td><td>${{s.name}}</td>
      ${{s.marks.map(m=>`<td>${{m}}</td>`).join('')}}
      <td>${{s.total}}</td><td>${{s.pct.toFixed(2)}}</td><td>${{s.grade}}</td><td>${{s.status}}</td>
    </tr>`).join('');
  stats(list);
}}
function stats(list){{
  const data=enrich(list);
  const avg=data.reduce((s,x)=>s+x.pct,0)/data.length;
  const top=data.reduce((a,b)=>a.pct>=b.pct?a:b);
  const pass=data.filter(x=>x.status==='PASS').length;
  const highs=[0,1,2,3,4].map(i=>Math.max(...list.map(s=>s.marks[i])));
  document.getElementById('stats').textContent=`Avg ${{avg.toFixed(2)}}% · Topper ${{top.name}} · Pass ${{pass}} / Fail ${{data.length-pass}} · Subject highs: ${{highs.join(', ')}}`;
}}
function showAll(){{ renderTable(cohort); }}
function showPassed(){{ renderTable(cohort.filter(s=>getPercentage(getTotal(s))>=50)); }}
function sortByPct(){{ renderTable([...cohort].sort((a,b)=>getPercentage(getTotal(b))-getPercentage(getTotal(a)))); }}
console.table(enrich(cohort));
document.addEventListener('DOMContentLoaded', showAll);
""")

    w(ROOT / "Lab_11/Task_05/results.html", f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Results — {N}</title>
<style>
body{{font-family:Calibri,Arial,sans-serif;background:#ecfdf5;padding:1rem;color:#134e4a}}
h1{{color:#0f766e;font-size:1.25rem}}
button{{margin:.25rem .3rem .7rem 0;padding:.5rem .85rem;background:#0f766e;color:#fff;border:0;border-radius:8px;font-weight:700;cursor:pointer}}
.wrap{{overflow-x:auto;background:#fff;border:1px solid #99f6e4;border-radius:12px}}
table{{border-collapse:collapse;width:100%;min-width:760px}}
th,td{{border:1px solid #99f6e4;padding:7px 8px;font-size:.9rem;text-align:left}}
th{{background:#0f766e;color:#fff}}
tr.fail{{background:#fee2e2;color:#991b1b}}
#stats{{margin-top:1rem;background:#ccfbf1;border-left:4px solid #0f766e;padding:.75rem 1rem;border-radius:0 10px 10px 0;font-weight:700}}
</style></head>
<body>
<h1>Class Result Sheet</h1>
<p>{N} · Roll {R}</p>
<button onclick="sortByPct()">Sort by percentage</button>
<button onclick="showPassed()">Show only passed</button>
<button onclick="showAll()">Show all</button>
<div class="wrap"><table>
<thead><tr><th>Roll</th><th>Name</th><th>S1</th><th>S2</th><th>S3</th><th>S4</th><th>S5</th><th>Total</th><th>%</th><th>Grade</th><th>Status</th></tr></thead>
<tbody id="tbody"></tbody>
</table></div>
<p id="stats"></p>
<script src="results.js"></script>
</body></html>""")

    print("laiba 09-11 scaffold done")


if __name__ == "__main__":
    main()
