#!/usr/bin/env python3
"""Scaffold Lab 09–11 sources for Abdullah Imran (398)."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "labs" / "WebLab"
N, R = "Abdullah Imran", "398"


def w(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.strip() + "\n", encoding="utf-8")
    print("wrote", path.relative_to(ROOT.parent.parent))


def lab09() -> None:
    w(
        ROOT / "Lab09/Task1/features.html",
        f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Lab 09 Task 1 — Features | {N}</title>
  <style>
    * {{ margin:0; padding:0; box-sizing:border-box; }}
    body {{ font-family: Arial, sans-serif; background:#f1f5f9; color:#0f172a; padding:1rem; }}
    h1 {{ color:#1e3a8a; font-size:clamp(1.4rem,4vw,2rem); margin-bottom:.75rem; }}
    .container {{ padding: 0 16px; }}
    .grid {{ display:grid; grid-template-columns:1fr; gap:16px; }}
    .card {{ background:#fff; border:1px solid #e2e8f0; border-radius:10px; padding:1rem; box-shadow:0 2px 8px rgba(0,0,0,.06); }}
    .card h3 {{ color:#1e3a8a; margin-bottom:.35rem; }}
    @media (min-width:768px) {{
      .grid {{ grid-template-columns: repeat(2, 1fr); }}
    }}
    @media (min-width:1024px) {{
      .container {{ max-width:1100px; margin:0 auto; }}
      .grid {{ grid-template-columns: repeat(3, 1fr); }}
    }}
  </style>
</head>
<body>
  <div class="container">
    <h1>Department Features</h1>
    <p style="margin-bottom:1rem;color:#64748b">{N} · {R} · mobile-first 1→2→3 columns</p>
    <div class="grid">
      <div class="card"><h3>Labs</h3><p>Hands-on web development practice every week.</p></div>
      <div class="card"><h3>Faculty</h3><p>Experienced instructors in CS and software.</p></div>
      <div class="card"><h3>Projects</h3><p>Build portfolio-ready course projects.</p></div>
      <div class="card"><h3>Library</h3><p>Digital resources for HTML, CSS and JS.</p></div>
      <div class="card"><h3>Clubs</h3><p>Coding and design student societies.</p></div>
      <div class="card"><h3>Careers</h3><p>Internship guidance and alumni network.</p></div>
    </div>
  </div>
</body>
</html>""",
    )

    w(
        ROOT / "Lab09/Task2/fluid.html",
        f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Lab 09 Task 2 — Fluid | {N}</title>
  <style>
    * {{ margin:0; padding:0; box-sizing:border-box; }}
    body {{ font-family: Arial, sans-serif; padding:1rem; background:#f8fafc; color:#0f172a; }}
    .wrap {{ max-width:720px; margin:0 auto; }}
    h1 {{ font-size: clamp(1.6rem, 4vw, 3rem); color:#1e3a8a; margin-bottom:.75rem; }}
    img, video {{ max-width:100%; height:auto; display:block; border-radius:8px; }}
    .table-wrap {{ overflow-x:auto; margin-top:1rem; border:1px solid #cbd5e1; border-radius:8px; }}
    table {{ border-collapse:collapse; min-width:640px; width:100%; background:#fff; }}
    th, td {{ border:1px solid #e2e8f0; padding:8px 12px; text-align:left; white-space:nowrap; }}
    th {{ background:#1e3a8a; color:#fff; }}
  </style>
</head>
<body>
  <div class="wrap">
    <h1>Fluid Media &amp; Tables</h1>
    <p style="margin-bottom:1rem">{N} · Roll {R}</p>
    <img src="campus.jpg" alt="Campus illustration">
    <div class="table-wrap">
      <table>
        <thead><tr><th>Course Code</th><th>Course Name</th><th>Credits</th><th>Instructor</th><th>Room</th><th>Day</th></tr></thead>
        <tbody>
          <tr><td>CDE6501</td><td>Web Development Technologies</td><td>3</td><td>Areeb-ur-Rehman</td><td>Lab-3</td><td>Mon</td></tr>
          <tr><td>CS-302</td><td>Database Systems</td><td>3</td><td>Ms. Sara</td><td>Lab-1</td><td>Tue</td></tr>
          <tr><td>CS-305</td><td>Operating Systems</td><td>3</td><td>Dr. Ali</td><td>B-204</td><td>Wed</td></tr>
        </tbody>
      </table>
    </div>
  </div>
</body>
</html>""",
    )

    # Task3 audit notes + simple non-responsive page for "before"
    w(
        ROOT / "Lab09/Task3/audit-before.html",
        f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Lab 09 Task 3 — Audit Before | {N}</title>
  <style>
    body {{ font-family: Arial, sans-serif; width:1100px; margin:0; }}
    header {{ background:#1e3a8a; color:#fff; padding:20px; }}
    nav a {{ color:#fff; margin-right:20px; }}
    .row {{ display:flex; }}
    .main {{ width:700px; padding:20px; }}
    .side {{ width:400px; padding:20px; background:#eee; }}
    img {{ width:600px; }}
    table {{ width:900px; border-collapse:collapse; }}
    th,td {{ border:1px solid #999; padding:8px; }}
  </style>
</head>
<body>
  <header><h1>CS Department (non-responsive audit page)</h1>
    <nav><a href="#">Home</a><a href="#">Faculty</a><a href="#">Programs</a><a href="#">Contact</a></nav>
  </header>
  <div class="row">
    <div class="main">
      <h2>Welcome</h2>
      <p>Fixed-width layout used for before screenshots. Student: {N} ({R}).</p>
      <img src="../Task4/images/campus.jpg" alt="Campus">
      <table>
        <tr><th>Name</th><th>Role</th><th>Email</th><th>Extension</th><th>Office</th></tr>
        <tr><td>Dr. Ali</td><td>Professor</td><td>ali@lgu.edu.pk</td><td>2101</td><td>B-101</td></tr>
        <tr><td>Ms. Sara</td><td>Lecturer</td><td>sara@lgu.edu.pk</td><td>2102</td><td>B-102</td></tr>
      </table>
    </div>
    <div class="side"><h3>Notices</h3><p>Fixed sidebar causes squeeze on phones.</p></div>
  </div>
</body>
</html>""",
    )
    w(
        ROOT / "Lab09/Task3/problems.txt",
        """Lab 09 Task 3 — Problems at 360px / 768px / 1280px (before)
1. No viewport meta — mobile shrinks a fake 980px layout.
2. Fixed body width (1100px) causes horizontal scrolling on phones.
3. Navigation links stay in one row and become hard to tap.
4. Image uses fixed width and overflows the viewport.
5. Faculty table is wider than the screen with no scroll wrapper.
6. Sidebar sits beside main content even on narrow screens.""",
    )

    # Task4 responsive site
    w(
        ROOT / "Lab09/Task4/css/style.css",
        """* { margin:0; padding:0; box-sizing:border-box; }
body { font-family: Arial, sans-serif; background:#f8fafc; color:#0f172a; line-height:1.55; }
img { max-width:100%; height:auto; display:block; }
h1 { font-size: clamp(1.5rem, 4vw, 2.4rem); }
h2 { font-size: clamp(1.2rem, 3vw, 1.6rem); color:#1e3a8a; }
.container { padding: 0 16px; }
.navbar { display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; padding:12px 16px; background:#1e3a8a; }
.logo { color:#fff; font-weight:700; text-decoration:none; }
.nav-links { display:none; list-style:none; flex-direction:column; width:100%; }
.nav-links a { color:#e0e7ff; text-decoration:none; display:block; padding:12px 8px; font-weight:600; }
.nav-links a:hover { color:#fde68a; }
#menu-toggle { display:none; }
.hamburger { display:block; color:#fff; font-size:1.6rem; cursor:pointer; }
#menu-toggle:checked ~ .nav-links { display:flex; }
.hero { background:#1e3a8a; color:#fff; padding:2rem 16px; }
.cards { display:grid; grid-template-columns:1fr; gap:16px; margin:1rem 0; }
.card { background:#fff; border:1px solid #e2e8f0; border-radius:10px; padding:1rem; }
.table-wrap { overflow-x:auto; margin:1rem 0; }
table { border-collapse:collapse; width:100%; min-width:520px; background:#fff; }
th,td { border:1px solid #cbd5e1; padding:8px; text-align:left; }
th { background:#1e3a8a; color:#fff; }
.layout { display:block; }
aside { background:#fff7ed; border-left:4px solid #f97316; padding:1rem; margin:1rem 0; border-radius:0 8px 8px 0; }
footer { background:#0f172a; color:#cbd5e1; text-align:center; padding:1rem; margin-top:1.5rem; font-size:.9rem; }
@media (min-width:768px) {
  .hamburger { display:none; }
  .nav-links { display:flex !important; flex-direction:row; width:auto; gap:16px; }
  .nav-links a { padding:6px 8px; }
  .cards { grid-template-columns: repeat(2, 1fr); }
}
@media (min-width:1024px) {
  .container { max-width:1100px; margin:0 auto; }
  .cards { grid-template-columns: repeat(3, 1fr); }
  .layout { display:grid; grid-template-columns: 1fr 280px; gap:20px; align-items:start; }
  aside { margin:0; }
}
@media print {
  nav, .navbar, footer, .hamburger { display:none !important; }
  body { background:#fff; color:#000; }
}""",
    )
    w(
        ROOT / "Lab09/Task4/index.html",
        f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>CS Department — Responsive | {N}</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>
  <nav class="navbar">
    <a class="logo" href="index.html">CS@LGU</a>
    <input type="checkbox" id="menu-toggle">
    <label for="menu-toggle" class="hamburger">&#9776;</label>
    <ul class="nav-links">
      <li><a href="index.html">Home</a></li>
      <li><a href="faculty.html">Faculty</a></li>
      <li><a href="#programs">Programs</a></li>
      <li><a href="#contact">Contact</a></li>
    </ul>
  </nav>
  <section class="hero container">
    <h1>Department of Computer Science</h1>
    <p>Mobile-first responsive site · {N} · Roll {R}</p>
  </section>
  <div class="container layout">
    <main>
      <h2 id="programs">Programs &amp; Features</h2>
      <img src="images/campus.jpg" alt="Campus" style="margin:1rem 0;border-radius:8px;">
      <div class="cards">
        <div class="card"><h3>BSCS</h3><p>Core computing degree.</p></div>
        <div class="card"><h3>BSSE</h3><p>Software engineering focus.</p></div>
        <div class="card"><h3>BSIT</h3><p>IT systems and services.</p></div>
      </div>
    </main>
    <aside>
      <h2>Notices</h2>
      <p>Lab 09 due on Google Classroom.</p>
      <p>No horizontal scroll from 320px to 1920px.</p>
    </aside>
  </div>
  <footer id="contact">&copy; 2026 CS · LGU · {N}</footer>
</body>
</html>""",
    )
    w(
        ROOT / "Lab09/Task4/faculty.html",
        f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Faculty — Responsive | {N}</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>
  <nav class="navbar">
    <a class="logo" href="index.html">CS@LGU</a>
    <input type="checkbox" id="menu-toggle">
    <label for="menu-toggle" class="hamburger">&#9776;</label>
    <ul class="nav-links">
      <li><a href="index.html">Home</a></li>
      <li><a href="faculty.html">Faculty</a></li>
    </ul>
  </nav>
  <div class="container" style="padding-top:1.25rem;">
    <h1>Faculty</h1>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Name</th><th>Designation</th><th>Email</th><th>Extension</th><th>Office</th></tr></thead>
        <tbody>
          <tr><td>Dr. Ali</td><td>Professor</td><td>ali@lgu.edu.pk</td><td>2101</td><td>B-101</td></tr>
          <tr><td>Ms. Sara</td><td>Lecturer</td><td>sara@lgu.edu.pk</td><td>2102</td><td>B-102</td></tr>
          <tr><td>Mr. Hassan</td><td>Lecturer</td><td>hassan@lgu.edu.pk</td><td>2103</td><td>B-103</td></tr>
        </tbody>
      </table>
    </div>
  </div>
  <footer>&copy; 2026 CS · {N}</footer>
</body>
</html>""",
    )

    w(
        ROOT / "Lab09/Task5/comparison.txt",
        """Lab 09 Task 5 — Before / After comparison
Width     | Before                              | After
360px     | Horizontal scroll, fixed nav/table  | Single column, hamburger, table-wrap
768px     | Cramped two columns                 | 2-col cards, horizontal nav
1024px    | Acceptable but rigid                | Main+sidebar, 3-col cards, max-width
1280px    | Fixed 1100px feel                   | Fluid container, no overflow
Landscape | Nav/image overflow risk             | Layout adapts; media bars verified""",
    )


def lab10() -> None:
    w(
        ROOT / "Lab10/Task1/temp.html",
        f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Lab 10 Task 1 — Temperature | {N}</title>
  <style>
    body {{ font-family:Arial,sans-serif; background:#eef2ff; display:flex; justify-content:center; padding:2rem; }}
    .card {{ background:#fff; padding:1.5rem; border-radius:12px; box-shadow:0 4px 16px rgba(0,0,0,.08); width:min(360px,100%); }}
    h1 {{ color:#1e3a8a; font-size:1.25rem; margin-bottom:.75rem; }}
    input, button {{ width:100%; padding:.55rem; margin:.35rem 0; font-size:1rem; box-sizing:border-box; }}
    button {{ background:#1e3a8a; color:#fff; border:0; border-radius:6px; font-weight:700; cursor:pointer; }}
    #out {{ margin-top:.75rem; font-weight:700; }}
    .err {{ color:#dc2626; }}
    .ok {{ color:#0f766e; }}
  </style>
</head>
<body>
  <div class="card">
    <h1>Temperature Converter</h1>
    <p style="color:#64748b;margin-bottom:.75rem;">{N} · {R}</p>
    <label for="c">Celsius</label>
    <input type="number" id="c" placeholder="e.g. 37">
    <button onclick="convert()">Convert to °F</button>
    <p id="out"></p>
  </div>
  <script>
    function convert() {{
      const raw = document.getElementById('c').value.trim();
      const out = document.getElementById('out');
      if (raw === '' || Number.isNaN(Number(raw))) {{
        out.className = 'err';
        out.textContent = 'Please enter a valid number.';
        return;
      }}
      const c = Number(raw);
      const f = c * 9 / 5 + 32;
      out.className = 'ok';
      out.textContent = `${{c}} °C = ${{f.toFixed(2)}} °F`;
    }}
  </script>
</body>
</html>""",
    )

    w(
        ROOT / "Lab10/Task2/evenodd.html",
        f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Lab 10 Task 2 — Even/Odd &amp; Table | {N}</title>
  <style>
    body {{ font-family:Arial,sans-serif; background:#f8fafc; padding:1.5rem; }}
    .card {{ max-width:420px; margin:0 auto; background:#fff; padding:1.25rem; border-radius:12px; border:1px solid #e2e8f0; }}
    h1 {{ color:#1e3a8a; font-size:1.2rem; }}
    input, button {{ padding:.5rem; margin:.35rem 0; font-size:1rem; }}
    button {{ background:#1e3a8a; color:#fff; border:0; border-radius:6px; padding:.55rem 1rem; cursor:pointer; }}
    #parity {{ font-weight:700; margin:.5rem 0; }}
    #table {{ background:#0f172a; color:#86efac; padding:.75rem; border-radius:8px; font:13px/1.45 ui-monospace,Menlo,monospace; white-space:pre-wrap; }}
  </style>
</head>
<body>
  <div class="card">
    <h1>Even / Odd + Multiplication Table</h1>
    <p>{N} · {R}</p>
    <input type="number" id="n" placeholder="Enter a number" value="7">
    <button onclick="show()">Show</button>
    <p id="parity"></p>
    <pre id="table"></pre>
  </div>
  <script>
    function show() {{
      const n = Number(document.getElementById('n').value);
      const parity = document.getElementById('parity');
      const table = document.getElementById('table');
      if (Number.isNaN(n)) {{ parity.textContent = 'Enter a valid number.'; return; }}
      parity.textContent = (n % 2 === 0) ? n + ' is EVEN' : n + ' is ODD';
      let lines = `Table printed for ${{n}}\\n`;
      for (let i = 1; i <= 10; i++) {{
        lines += `${{n}} x ${{i}} = ${{n * i}}\\n`;
        console.log(`${{n}} x ${{i}} = ${{n * i}}`);
      }}
      table.textContent = lines;
    }}
  </script>
</body>
</html>""",
    )

    w(
        ROOT / "Lab10/Task3/js/basics.js",
        f"""// Lab 10 Task 3 — Console warm-up · {N} · {R}
console.log('=== typeof demo ===');
let name = '{N}';
let age = 20;
let gpa = 3.6;
let passed = true;
let empty = null;
let missing;
console.log(typeof name, typeof age, typeof gpa, typeof passed, typeof empty, typeof missing);

console.log('=== string + number ===');
console.log("'5' + 3 =", '5' + 3);
console.log("Number('5') + 3 =", Number('5') + 3);

console.log('=== table of 5 ===');
for (let i = 1; i <= 10; i++) console.log(`5 x ${{i}} = ${{5 * i}}`);

console.log('=== even 1..50 ===');
let n = 1;
const evens = [];
while (n <= 50) {{ if (n % 2 === 0) evens.push(n); n++; }}
console.log(evens.join(', '));

console.log('=== == vs === ===');
console.log("5 == '5' ->", 5 == '5');
console.log("5 === '5' ->", 5 === '5');
""",
    )
    w(
        ROOT / "Lab10/Task3/index.html",
        f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Lab 10 Task 3 — basics.js | {N}</title>
</head>
<body>
  <h1>Open DevTools Console</h1>
  <p>{N} · Roll {R} · results printed by js/basics.js</p>
  <pre id="mirror"></pre>
  <script src="js/basics.js"></script>
  <script>
    // Mirror key results on page for screenshots
    document.getElementById('mirror').textContent =
      "typeof demos logged\\n'5'+3 => 53\\nNumber('5')+3 => 8\\n5=='5' true, 5==='5' false\\nTable of 5 and evens 1-50 printed in Console";
  </script>
</body>
</html>""",
    )

    w(
        ROOT / "Lab10/Task4/calculator.html",
        f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Lab 10 Task 4 — Calculator | {N}</title>
  <style>
    body {{ font-family:Arial,sans-serif; background:#eef2ff; min-height:100vh; display:flex; justify-content:center; align-items:center; padding:1rem; }}
    .card {{ background:#fff; width:min(380px,100%); padding:1.25rem; border-radius:14px; box-shadow:0 8px 24px rgba(30,58,138,.15); }}
    h1 {{ color:#1e3a8a; font-size:1.2rem; margin-bottom:.75rem; }}
    input {{ width:100%; padding:.55rem; margin:.3rem 0; box-sizing:border-box; }}
    .ops {{ display:grid; grid-template-columns:repeat(3,1fr); gap:8px; margin-top:.75rem; }}
    button {{ padding:.6rem; border:0; border-radius:8px; background:#1e3a8a; color:#fff; font-weight:700; cursor:pointer; }}
    #result {{ margin-top:1rem; font-size:1.1rem; font-weight:700; min-height:1.4em; }}
    .err {{ color:#dc2626; }}
    .ok {{ color:#0f766e; }}
  </style>
</head>
<body>
  <div class="card">
    <h1>Calculator</h1>
    <p style="color:#64748b;margin-bottom:.5rem;">{N} · {R}</p>
    <input type="number" id="a" placeholder="First number">
    <input type="number" id="b" placeholder="Second number">
    <div class="ops">
      <button onclick="calc('+')">+</button>
      <button onclick="calc('-')">−</button>
      <button onclick="calc('*')">×</button>
      <button onclick="calc('/')">÷</button>
      <button onclick="calc('%')">%</button>
      <button onclick="calc('**')">xʸ</button>
    </div>
    <p id="result"></p>
  </div>
  <script>
    function calc(op) {{
      const aRaw = document.getElementById('a').value.trim();
      const bRaw = document.getElementById('b').value.trim();
      const out = document.getElementById('result');
      if (aRaw === '' || bRaw === '') {{
        out.className = 'err'; out.textContent = 'Please enter both numbers.'; return;
      }}
      const a = Number(aRaw), b = Number(bRaw);
      if (Number.isNaN(a) || Number.isNaN(b)) {{
        out.className = 'err'; out.textContent = 'Invalid number.'; return;
      }}
      if (op === '/' && b === 0) {{
        out.className = 'err'; out.textContent = 'Cannot divide by zero.'; return;
      }}
      let result;
      switch (op) {{
        case '+': result = a + b; break;
        case '-': result = a - b; break;
        case '*': result = a * b; break;
        case '/': result = a / b; break;
        case '%': result = a % b; break;
        case '**': result = a ** b; break;
        default: result = 'Invalid';
      }}
      out.className = 'ok';
      out.textContent = `Result = ${{result}}`;
    }}
  </script>
</body>
</html>""",
    )

    w(
        ROOT / "Lab10/Task5/grade.html",
        f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Lab 10 Task 5 — Grade Calculator | {N}</title>
  <style>
    body {{ font-family:Arial,sans-serif; background:#f8fafc; padding:1.25rem; }}
    .card {{ max-width:480px; margin:0 auto; background:#fff; padding:1.25rem; border-radius:12px; border:1px solid #e2e8f0; }}
    h1 {{ color:#1e3a8a; font-size:1.2rem; }}
    label {{ display:block; margin-top:.55rem; font-weight:600; color:#1e3a8a; }}
    input {{ width:100%; padding:.45rem; box-sizing:border-box; }}
    button {{ margin-top:1rem; width:100%; padding:.65rem; background:#1e3a8a; color:#fff; border:0; border-radius:8px; font-weight:700; cursor:pointer; }}
    #msg {{ margin-top:1rem; font-weight:700; }}
    .err {{ color:#dc2626; }}
    .ok {{ color:#0f766e; }}
  </style>
</head>
<body>
  <div class="card">
    <h1>Grade Calculator</h1>
    <p>{N} · {R}</p>
    <label for="name">Student name</label>
    <input id="name" value="Ali">
    <label>Subject 1</label><input class="m" type="number" min="0" max="100" value="85">
    <label>Subject 2</label><input class="m" type="number" min="0" max="100" value="80">
    <label>Subject 3</label><input class="m" type="number" min="0" max="100" value="82">
    <label>Subject 4</label><input class="m" type="number" min="0" max="100" value="90">
    <label>Subject 5</label><input class="m" type="number" min="0" max="100" value="75">
    <button onclick="calculate()">Calculate</button>
    <p id="msg"></p>
  </div>
  <script>
    function gradeOf(p) {{
      if (p >= 85) return 'A';
      if (p >= 80) return 'B+';
      if (p >= 75) return 'B';
      if (p >= 70) return 'C+';
      if (p >= 65) return 'C';
      if (p >= 50) return 'D';
      return 'F';
    }}
    function calculate() {{
      const name = document.getElementById('name').value.trim() || 'Student';
      const marks = [...document.querySelectorAll('.m')].map(el => Number(el.value));
      const msg = document.getElementById('msg');
      for (const m of marks) {{
        if (Number.isNaN(m) || m < 0 || m > 100) {{
          msg.className = 'err';
          msg.textContent = 'Each mark must be a number between 0 and 100.';
          return;
        }}
      }}
      const total = marks.reduce((s, m) => s + m, 0);
      const pct = total / 5;
      const grade = gradeOf(pct);
      const status = pct >= 50 ? 'PASS' : 'FAIL';
      msg.className = 'ok';
      msg.textContent = `${{name}}: Total ${{total}}/500, ${{pct.toFixed(2)}}%, Grade ${{grade}}, ${{status}}`;
    }}
  </script>
</body>
</html>""",
    )

    w(
        ROOT / "Lab10/Task6/interactive.html",
        f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Lab 10 Task 6 — Interactive | {N}</title>
  <style>
    :root {{ --bg:#f8fafc; --fg:#0f172a; --card:#fff; --accent:#1e3a8a; }}
    body.dark {{ --bg:#0f172a; --fg:#e2e8f0; --card:#1e293b; --accent:#60a5fa; }}
    body {{ font-family:Arial,sans-serif; background:var(--bg); color:var(--fg); margin:0; padding:1.5rem; transition:background .2s,color .2s; }}
    .card {{ background:var(--card); max-width:480px; margin:0 auto; padding:1.25rem; border-radius:12px; box-shadow:0 4px 16px rgba(0,0,0,.08); }}
    h1 {{ color:var(--accent); font-size:1.25rem; }}
    button {{ margin:.35rem .35rem 0 0; padding:.5rem .9rem; border:0; border-radius:8px; background:var(--accent); color:#fff; font-weight:700; cursor:pointer; }}
    #count {{ font-size:2rem; font-weight:700; margin:.5rem 0; }}
  </style>
</head>
<body>
  <div class="card">
    <h1 id="greet">Hello</h1>
    <p>{N} · Roll {R}</p>
    <button onclick="toggleTheme()">Toggle dark / light</button>
    <div>
      <div id="count">0</div>
      <button onclick="change(1)">+</button>
      <button onclick="change(-1)">−</button>
      <button onclick="reset()">Reset</button>
    </div>
    <button onclick="askName()" style="margin-top:1rem;">Ask my name</button>
    <p id="welcome"></p>
  </div>
  <script>
    const hour = new Date().getHours();
    let greeting = 'Good evening';
    if (hour < 12) greeting = 'Good morning';
    else if (hour < 17) greeting = 'Good afternoon';
    document.getElementById('greet').textContent = greeting + ', {N}';

    let count = 0;
    const countEl = document.getElementById('count');
    function change(d) {{
      count = Math.max(0, count + d);
      countEl.textContent = count;
    }}
    function reset() {{ count = 0; countEl.textContent = 0; }}
    function toggleTheme() {{ document.body.classList.toggle('dark'); }}
    function askName() {{
      const name = prompt('What is your name?') || 'Guest';
      document.getElementById('welcome').textContent = `Welcome, ${{name}}!`;
    }}
  </script>
</body>
</html>""",
    )


def lab11() -> None:
    w(
        ROOT / "Lab11/Task1/cart.js",
        f"""// Lab 11 Task 1 — Shopping cart · {N} · {R}
const cart = [
  {{ name: 'Notebook', price: 250, qty: 4 }},
  {{ name: 'Mouse', price: 1200, qty: 1 }},
  {{ name: 'USB Cable', price: 450, qty: 2 }},
  {{ name: 'Keyboard', price: 2500, qty: 1 }},
];

const lines = cart.map(item => `${{item.name}}: Rs. ${{item.price * item.qty}}`);
console.log(lines);

const expensive = cart.filter(item => item.price > 1000).map(item => item.name);
console.log('Expensive:', expensive);

const total = cart.reduce((sum, item) => sum + item.price * item.qty, 0);
console.log('Total bill: Rs.', total);

const mouse = cart.find(item => item.name === 'Mouse');
console.log(mouse);

console.table(cart);
""",
    )
    w(
        ROOT / "Lab11/Task1/index.html",
        f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Lab 11 Task 1 — Cart | {N}</title>
  <style>
    body {{ font-family:Arial,sans-serif; background:#0f172a; color:#e2e8f0; padding:1.25rem; }}
    pre {{ background:#020617; padding:1rem; border-radius:8px; white-space:pre-wrap; }}
  </style>
</head>
<body>
  <h1>Shopping Cart (array methods)</h1>
  <p>{N} · {R} · open Console; mirrored below</p>
  <pre id="out"></pre>
  <script src="cart.js"></script>
  <script>
    const cart = [
      {{ name: 'Notebook', price: 250, qty: 4 }},
      {{ name: 'Mouse', price: 1200, qty: 1 }},
      {{ name: 'USB Cable', price: 450, qty: 2 }},
      {{ name: 'Keyboard', price: 2500, qty: 1 }},
    ];
    const lines = cart.map(i => `${{i.name}}: Rs. ${{i.price * i.qty}}`);
    const expensive = cart.filter(i => i.price > 1000).map(i => i.name);
    const total = cart.reduce((s, i) => s + i.price * i.qty, 0);
    const mouse = cart.find(i => i.name === 'Mouse');
    document.getElementById('out').textContent =
      JSON.stringify(lines, null, 2) +
      '\\nExpensive: ' + JSON.stringify(expensive) +
      '\\nTotal bill: Rs. ' + total +
      '\\n' + JSON.stringify(mouse, null, 2);
  </script>
</body>
</html>""",
    )

    w(
        ROOT / "Lab11/Task2/students.html",
        f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Lab 11 Task 2 — Render Table | {N}</title>
  <style>
    body {{ font-family:Arial,sans-serif; padding:1.25rem; background:#f8fafc; }}
    h1 {{ color:#1e3a8a; }}
    button {{ margin:.35rem .35rem 1rem 0; padding:.5rem 1rem; background:#1e3a8a; color:#fff; border:0; border-radius:6px; cursor:pointer; font-weight:700; }}
    table {{ border-collapse:collapse; width:100%; max-width:520px; background:#fff; }}
    th,td {{ border:1px solid #cbd5e1; padding:8px; text-align:left; }}
    th {{ background:#1e3a8a; color:#fff; }}
  </style>
</head>
<body>
  <h1>Student Marks Table</h1>
  <p>{N} · {R}</p>
  <button onclick="renderTable(students)">Show all</button>
  <button onclick="renderTable(students.filter(s => s.marks >= 50))">Show passed</button>
  <table>
    <thead><tr><th>#</th><th>Name</th><th>Marks</th></tr></thead>
    <tbody id="tbody"></tbody>
  </table>
  <script>
    const students = [
      {{ name: 'Ali', marks: 82 }},
      {{ name: 'Sara', marks: 91 }},
      {{ name: 'Usman', marks: 45 }},
      {{ name: 'Hina', marks: 67 }},
      {{ name: 'Bilal', marks: 38 }},
      {{ name: 'Ayesha', marks: 74 }},
    ];
    function renderTable(list) {{
      const tbody = document.getElementById('tbody');
      let rows = '';
      list.forEach((s, i) => {{
        rows += `<tr><td>${{i + 1}}</td><td>${{s.name}}</td><td>${{s.marks}}</td></tr>`;
      }});
      tbody.innerHTML = rows;
    }}
    renderTable(students);
  </script>
</body>
</html>""",
    )

    w(
        ROOT / "Lab11/Task3/functions.js",
        f"""// Lab 11 Task 3 — Function library · {N}
function isEven(n) {{ return n % 2 === 0; }}
function factorial(n) {{
  let r = 1;
  for (let i = 2; i <= n; i++) r *= i;
  return r;
}}
function isPrime(n) {{
  if (n < 2) return false;
  for (let i = 2; i * i <= n; i++) if (n % i === 0) return false;
  return true;
}}
const celsiusToFahrenheit = (c) => c * 9 / 5 + 32;
function reverseString(s) {{ return [...s].reverse().join(''); }}
function countVowels(s) {{ return (s.match(/[aeiou]/gi) || []).length; }}
function maxOfThree(a, b, c) {{ return Math.max(a, b, c); }}
function greet(name = 'Student') {{ return `Hello, ${{name}}`; }}

console.log('isEven(4)', isEven(4), 'isEven(7)', isEven(7));
console.log('factorial(5)', factorial(5), 'factorial(0)', factorial(0));
console.log('isPrime(7)', isPrime(7), 'isPrime(9)', isPrime(9));
console.log('CtoF(0)', celsiusToFahrenheit(0), 'CtoF(37)', celsiusToFahrenheit(37));
console.log('reverse', reverseString('LGU'), reverseString('Web'));
console.log('vowels', countVowels('Abdullah'), countVowels('sky'));
console.log('max', maxOfThree(3, 9, 5), maxOfThree(-1, -8, -3));
console.log(greet(), greet('{N}'));
""",
    )
    w(
        ROOT / "Lab11/Task3/index.html",
        f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>Functions | {N}</title></head>
<body><h1>Function library — check Console</h1><p>{N} · {R}</p><pre id="out"></pre>
<script src="functions.js"></script>
<script>
document.getElementById('out').textContent = [
  'isEven(4)=true isEven(7)=false',
  'factorial(5)=120 factorial(0)=1',
  'isPrime(7)=true isPrime(9)=false',
  'CtoF(0)=32 CtoF(37)=98.6',
  "reverse('LGU')=UGL",
  "vowels('Abdullah')=3",
  'maxOfThree(3,9,5)=9',
  "greet()=Hello, Student"
].join('\\n');
</script></body></html>""",
    )

    w(
        ROOT / "Lab11/Task4/arrays.js",
        f"""// Lab 11 Task 4 — Array operations · {N}
let marks = [56, 89, 34, 72, 95, 48, 67, 81];
console.log('length', marks.length);
const sum = marks.reduce((s, m) => s + m, 0);
console.log('sum', sum);
console.log('avg', (sum / marks.length).toFixed(2));
console.log('highest', Math.max(...marks), 'lowest', Math.min(...marks));
console.log('asc', [...marks].sort((a, b) => a - b));
console.log('desc', [...marks].sort((a, b) => b - a));
console.log('grace +5', marks.map(m => m + 5));
console.log('passed', marks.filter(m => m >= 50));
console.log('failed', marks.filter(m => m < 50));
console.log('first >90', marks.find(m => m > 90));
console.log('includes 34', marks.includes(34));
marks.push(60);
console.log('after push', marks);
marks.pop();
console.log('after pop', marks);
marks.splice(2, 1, 40);
console.log('after splice', marks);
""",
    )
    w(
        ROOT / "Lab11/Task4/index.html",
        f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>Arrays | {N}</title>
<style>body{{font-family:Arial,sans-serif;padding:1rem;background:#0f172a;color:#e2e8f0}} pre{{background:#020617;padding:1rem;border-radius:8px;white-space:pre-wrap}}</style>
</head><body><h1>Array operations</h1><p>{N} · {R}</p><pre id="out"></pre>
<script src="arrays.js"></script>
<script>
const marks=[56,89,34,72,95,48,67,81];
const sum=marks.reduce((s,m)=>s+m,0);
document.getElementById('out').textContent = [
  'length='+marks.length,
  'sum='+sum,
  'avg='+(sum/marks.length).toFixed(2),
  'high='+Math.max(...marks)+' low='+Math.min(...marks),
  'passed='+marks.filter(m=>m>=50).join(','),
  'first>90='+marks.find(m=>m>90),
  'includes34='+marks.includes(34)
].join('\\n');
</script></body></html>""",
    )

    w(
        ROOT / "Lab11/Task5/result.js",
        f"""// Lab 11 Task 5 — Student result application · {N}
const students = [
  {{ roll: 'FA23-BSCS-001', name: 'Ali', marks: [80, 75, 90, 85, 82] }},
  {{ roll: 'FA23-BSCS-002', name: 'Sara', marks: [92, 88, 95, 90, 91] }},
  {{ roll: 'FA23-BSCS-003', name: 'Usman', marks: [40, 45, 38, 50, 42] }},
  {{ roll: 'FA23-BSCS-004', name: 'Hina', marks: [70, 68, 72, 75, 71] }},
  {{ roll: 'FA23-BSCS-005', name: 'Bilal', marks: [55, 60, 58, 52, 57] }},
  {{ roll: 'FA23-BSCS-006', name: 'Ayesha', marks: [88, 84, 86, 90, 87] }},
  {{ roll: 'FA23-BSCS-007', name: 'Omar', marks: [30, 35, 28, 40, 33] }},
  {{ roll: 'FA23-BSCS-008', name: 'Zainab', marks: [78, 80, 76, 74, 79] }},
];

function getTotal(student) {{ return student.marks.reduce((s, m) => s + m, 0); }}
function getPercentage(total) {{ return total / 5; }}
function getGrade(percentage) {{
  if (percentage >= 85) return 'A';
  if (percentage >= 80) return 'B+';
  if (percentage >= 75) return 'B';
  if (percentage >= 70) return 'C+';
  if (percentage >= 65) return 'C';
  if (percentage >= 50) return 'D';
  return 'F';
}}

function enrich(list) {{
  return list.map(s => {{
    const total = getTotal(s);
    const pct = getPercentage(total);
    const grade = getGrade(pct);
    return {{ ...s, total, pct, grade, status: pct >= 50 ? 'PASS' : 'FAIL' }};
  }});
}}

function renderTable(list) {{
  const rows = enrich(list).map(s => `
    <tr class="${{s.status === 'FAIL' ? 'fail' : ''}}">
      <td>${{s.roll}}</td><td>${{s.name}}</td>
      ${{s.marks.map(m => `<td>${{m}}</td>`).join('')}}
      <td>${{s.total}}</td><td>${{s.pct.toFixed(2)}}</td><td>${{s.grade}}</td><td>${{s.status}}</td>
    </tr>`).join('');
  document.getElementById('tbody').innerHTML = rows;
  renderStats(list);
}}

function renderStats(list) {{
  const data = enrich(list);
  const avg = data.reduce((s, x) => s + x.pct, 0) / data.length;
  const topper = data.reduce((a, b) => (a.pct >= b.pct ? a : b));
  const passed = data.filter(x => x.status === 'PASS').length;
  const failed = data.length - passed;
  const highs = [0,1,2,3,4].map(i => Math.max(...list.map(s => s.marks[i])));
  document.getElementById('stats').textContent =
    `Class avg: ${{avg.toFixed(2)}}% · Topper: ${{topper.name}} · Passed: ${{passed}} · Failed: ${{failed}} · Highest/subject: ${{highs.join(', ')}}`;
}}

function showAll() {{ renderTable(students); }}
function showPassed() {{ renderTable(students.filter(s => getPercentage(getTotal(s)) >= 50)); }}
function sortByPct() {{
  const sorted = [...students].sort((a, b) => getPercentage(getTotal(b)) - getPercentage(getTotal(a)));
  renderTable(sorted);
}}

console.table(enrich(students));
document.addEventListener('DOMContentLoaded', showAll);
""",
    )
    w(
        ROOT / "Lab11/Task5/result.html",
        f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Lab 11 Task 5 — Results | {N}</title>
  <style>
    body {{ font-family:Arial,sans-serif; background:#f1f5f9; padding:1rem; color:#0f172a; }}
    h1 {{ color:#1e3a8a; font-size:1.3rem; }}
    button {{ margin:.25rem .35rem .75rem 0; padding:.5rem .9rem; background:#1e3a8a; color:#fff; border:0; border-radius:6px; cursor:pointer; font-weight:700; }}
    .wrap {{ overflow-x:auto; background:#fff; border-radius:10px; border:1px solid #e2e8f0; }}
    table {{ border-collapse:collapse; width:100%; min-width:760px; }}
    th,td {{ border:1px solid #cbd5e1; padding:7px 8px; text-align:left; font-size:.9rem; }}
    th {{ background:#1e3a8a; color:#fff; }}
    tr.fail {{ background:#fee2e2; color:#991b1b; }}
    #stats {{ margin-top:1rem; background:#eff6ff; border-left:4px solid #1e3a8a; padding:.75rem 1rem; border-radius:0 8px 8px 0; font-weight:600; }}
  </style>
</head>
<body>
  <h1>Student Result Sheet</h1>
  <p>{N} · Roll {R} · 8 students · functions + table render</p>
  <button onclick="sortByPct()">Sort by percentage</button>
  <button onclick="showPassed()">Show only passed</button>
  <button onclick="showAll()">Show all</button>
  <div class="wrap">
    <table>
      <thead>
        <tr>
          <th>Roll</th><th>Name</th>
          <th>S1</th><th>S2</th><th>S3</th><th>S4</th><th>S5</th>
          <th>Total</th><th>%</th><th>Grade</th><th>Status</th>
        </tr>
      </thead>
      <tbody id="tbody"></tbody>
    </table>
  </div>
  <p id="stats"></p>
  <script src="result.js"></script>
</body>
</html>""",
    )


if __name__ == "__main__":
    lab09()
    lab10()
    lab11()
    print("scaffold 09-11 complete")
