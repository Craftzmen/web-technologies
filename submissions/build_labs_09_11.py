#!/usr/bin/env python3
"""Screenshots + PDFs for Labs 09–11 (Abdullah Imran 398)."""
from __future__ import annotations

import html
import http.server
import socketserver
import subprocess
import threading
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
WEB = ROOT / "labs" / "WebLab"
SHOTS = ROOT / "submissions" / "screenshots"
REPORTS = ROOT / "submissions" / "reports"
PDFS = ROOT / "submissions"
ZIPS = ROOT / "submissions" / "zips"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
PORT = 8769
NAME, ROLL, SECTION = "Abdullah Imran", "398", "A"

BAR = """
(() => {
  const bar = document.createElement('div');
  bar.style.cssText = 'position:fixed;top:0;left:0;right:0;height:40px;background:#e8eaed;border-bottom:1px solid #dadce0;display:flex;align-items:center;padding:0 12px;font:13px/1.2 system-ui,sans-serif;z-index:999999;box-sizing:border-box;';
  const url = document.createElement('div');
  url.style.cssText = 'flex:1;background:#fff;border:1px solid #dadce0;border-radius:16px;padding:6px 14px;overflow:hidden;white-space:nowrap;text-overflow:ellipsis;';
  url.textContent = location.href;
  bar.appendChild(url);
  document.documentElement.style.paddingTop = '40px';
  document.body.prepend(bar);
})();
"""

CSS = """
@page { size: A4; margin: 18mm 14mm; }
body { font-family: Georgia, 'Times New Roman', serif; font-size: 11pt; line-height: 1.45; color: #111; }
h1,h2,h3,h4 { font-family: Arial, Helvetica, sans-serif; color: #1e3a8a; page-break-after: avoid; }
h1 { font-size: 18pt; text-align: center; margin-bottom: 0.2rem; }
h2 { font-size: 14pt; border-bottom: 2px solid #1e3a8a; padding-bottom: 0.2rem; margin-top: 1.4rem; }
h3 { font-size: 12pt; margin-top: 1.1rem; }
.meta { text-align: center; margin-bottom: 1.5rem; }
.meta table { margin: 0.75rem auto; border-collapse: collapse; }
.meta td { padding: 4px 14px; border: 1px solid #ccc; }
.cover { text-align: center; margin: 2rem 0 2.5rem; }
.uni { font-size: 14pt; font-weight: bold; color: #1e3a8a; }
.code { background: #f6f8fa; border: 1px solid #d0d7de; padding: 10px; font: 8.5pt/1.35 ui-monospace, Menlo, Consolas, monospace; white-space: pre-wrap; word-break: break-word; }
.shot img { max-width: 100%; height: auto; border: 1px solid #ccc; }
.cap { font-size: 9pt; color: #444; margin: 0.25rem 0 0.8rem; }
.task { page-break-inside: avoid; }
.answer { margin-bottom: 0.8rem; }
"""


def start_server():
    class H(http.server.SimpleHTTPRequestHandler):
        def __init__(self, *a, **k):
            super().__init__(*a, directory=str(WEB), **k)

        def log_message(self, *a):
            pass

    httpd = socketserver.TCPServer(("127.0.0.1", PORT), H)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd


def go(page, path, out, w=1100, h=800, full=True, extra=None):
    page.set_viewport_size({"width": w, "height": h})
    page.goto(f"http://127.0.0.1:{PORT}{path}", wait_until="domcontentloaded", timeout=60000)
    page.wait_for_timeout(350)
    page.evaluate(BAR)
    if extra:
        extra(page)
    page.screenshot(path=str(out), full_page=full)
    print("shot", out.name)


def capture():
    for lab in ("Lab09", "Lab10", "Lab11"):
        (SHOTS / lab).mkdir(parents=True, exist_ok=True)
    httpd = start_server()
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome")
        page = browser.new_page()

        # Lab 09
        go(page, "/Lab09/Task1/features.html", SHOTS / "Lab09/t1_phone.png", 375, 800)
        go(page, "/Lab09/Task1/features.html", SHOTS / "Lab09/t1_desktop.png", 1100, 700)
        go(page, "/Lab09/Task2/fluid.html", SHOTS / "Lab09/t2_fluid.png", 375, 800)
        go(page, "/Lab09/Task3/audit-before.html", SHOTS / "Lab09/t3_360.png", 360, 700)
        go(page, "/Lab09/Task3/audit-before.html", SHOTS / "Lab09/t3_768.png", 768, 700)
        go(page, "/Lab09/Task3/audit-before.html", SHOTS / "Lab09/t3_1280.png", 1280, 700)
        go(page, "/Lab09/Task4/index.html", SHOTS / "Lab09/t4_360.png", 360, 900)
        go(page, "/Lab09/Task4/index.html", SHOTS / "Lab09/t4_768.png", 768, 800)
        go(page, "/Lab09/Task4/index.html", SHOTS / "Lab09/t4_1024.png", 1024, 800)
        go(page, "/Lab09/Task4/index.html", SHOTS / "Lab09/t4_1280.png", 1280, 800)
        go(page, "/Lab09/Task4/index.html", SHOTS / "Lab09/t4_landscape.png", 800, 400)

        def open_ham(pg):
            if pg.locator(".hamburger").is_visible():
                pg.locator(".hamburger").click()
                pg.wait_for_timeout(200)

        go(page, "/Lab09/Task4/index.html", SHOTS / "Lab09/t4_mobile_nav.png", 360, 700, extra=open_ham)
        go(page, "/Lab09/Task4/faculty.html", SHOTS / "Lab09/t4_faculty.png", 375, 700)

        # Lab 10
        def fill_temp(pg):
            pg.fill("#c", "37")
            pg.click("button")
            pg.wait_for_timeout(150)

        go(page, "/Lab10/Task1/temp.html", SHOTS / "Lab10/t1_temp.png", 900, 700, extra=fill_temp)

        def show7(pg):
            pg.fill("#n", "7")
            pg.click("button")
            pg.wait_for_timeout(150)

        go(page, "/Lab10/Task2/evenodd.html", SHOTS / "Lab10/t2_evenodd.png", 900, 800, extra=show7)
        go(page, "/Lab10/Task3/index.html", SHOTS / "Lab10/t3_basics.png", 900, 600)

        def calc(pg):
            pg.fill("#a", "12")
            pg.fill("#b", "4")
            pg.click("button:has-text('×')")
            pg.wait_for_timeout(100)

        go(page, "/Lab10/Task4/calculator.html", SHOTS / "Lab10/t4_calc.png", 900, 700, extra=calc)

        def grade(pg):
            pg.click("button")
            pg.wait_for_timeout(100)

        go(page, "/Lab10/Task5/grade.html", SHOTS / "Lab10/t5_grade.png", 900, 900, extra=grade)

        def interact(pg):
            pg.click("button:has-text('+')")
            pg.click("button:has-text('+')")
            pg.wait_for_timeout(100)

        go(page, "/Lab10/Task6/interactive.html", SHOTS / "Lab10/t6_interactive.png", 900, 700, extra=interact)

        # Lab 11
        go(page, "/Lab11/Task1/index.html", SHOTS / "Lab11/t1_cart.png", 900, 800)
        go(page, "/Lab11/Task2/students.html", SHOTS / "Lab11/t2_all.png", 900, 700)

        def passed(pg):
            pg.click("button:has-text('Show passed')")
            pg.wait_for_timeout(150)

        go(page, "/Lab11/Task2/students.html", SHOTS / "Lab11/t2_passed.png", 900, 700, extra=passed)
        go(page, "/Lab11/Task3/index.html", SHOTS / "Lab11/t3_functions.png", 900, 700)
        go(page, "/Lab11/Task4/index.html", SHOTS / "Lab11/t4_arrays.png", 900, 700)
        go(page, "/Lab11/Task5/result.html", SHOTS / "Lab11/t5_all.png", 1200, 900)

        def sort_pass(pg):
            pg.click("button:has-text('Sort by percentage')")
            pg.wait_for_timeout(150)

        go(page, "/Lab11/Task5/result.html", SHOTS / "Lab11/t5_sorted.png", 1200, 900, extra=sort_pass)

        def only_pass(pg):
            pg.click("button:has-text('Show only passed')")
            pg.wait_for_timeout(150)

        go(page, "/Lab11/Task5/result.html", SHOTS / "Lab11/t5_passed.png", 1200, 900, extra=only_pass)

        browser.close()
    httpd.shutdown()


def read(p: Path) -> str:
    return p.read_text(encoding="utf-8", errors="replace") if p.exists() else f"[missing {p}]"


def code(title: str, path: Path) -> str:
    return f"<h4>{html.escape(title)}</h4><pre class='code'>{html.escape(read(path))}</pre>"


def img(lab: str, name: str, caption: str) -> str:
    p = SHOTS / lab / name
    if not p.exists():
        return f"<p><em>Missing {name}</em></p>"
    return f"<figure class='shot'><img src='{p.resolve().as_uri()}' alt='{html.escape(caption)}'><p class='cap'>{html.escape(caption)}</p></figure>"


def cover(num: str, title: str) -> str:
    return f"""
<div class="cover">
  <div class="uni">Lahore Garrison University</div>
  <div>Department of Computer Science</div>
  <p><strong>Web Development Technologies · CDE6501</strong></p>
  <h1>Laboratory Manual {num}</h1>
  <p>{html.escape(title)}</p>
  <div class="meta"><table>
    <tr><td><strong>Name</strong></td><td>{NAME}</td></tr>
    <tr><td><strong>Roll No.</strong></td><td>{ROLL}</td></tr>
    <tr><td><strong>Section</strong></td><td>{SECTION}</td></tr>
    <tr><td><strong>Instructor</strong></td><td>Areeb-ur-Rehman</td></tr>
  </table></div>
</div>"""


def doc(title: str, body: str) -> str:
    return f"<!DOCTYPE html><html lang='en'><head><meta charset='UTF-8'><title>{html.escape(title)}</title><style>{CSS}</style></head><body>{body}</body></html>"


def build09() -> str:
    L = "Lab09"
    W = WEB / "Lab09"
    b = cover("9", "Responsive Web Design: Media Queries, Mobile-First CSS and Device Emulation")
    b += "<h2>3. Laboratory Tasks</h2>"
    b += f"<div class='task'><h3>TASK 1: Mobile-First Features Section</h3>{code('features.html', W/'Task1/features.html')}{img(L,'t1_phone.png','375px — 1 column')}{img(L,'t1_desktop.png','1100px — 3 columns')}</div>"
    b += f"<div class='task'><h3>TASK 2: Fluid Images, Typography and Tables</h3>{code('fluid.html', W/'Task2/fluid.html')}{img(L,'t2_fluid.png','375px — fluid image + horizontal table wrap')}</div>"
    b += "<h2>4. Conceptual Student Tasks</h2>"
    b += f"<div class='task'><h3>TASK 3: Audit (before)</h3>{code('problems.txt', W/'Task3/problems.txt')}{img(L,'t3_360.png','Before @ 360px')}{img(L,'t3_768.png','Before @ 768px')}{img(L,'t3_1280.png','Before @ 1280px')}</div>"
    b += f"<div class='task'><h3>TASK 4: Convert to responsive</h3>{code('css/style.css', W/'Task4/css/style.css')}{code('index.html', W/'Task4/index.html')}{img(L,'t4_360.png','After @ 360px')}{img(L,'t4_mobile_nav.png','Hamburger open')}{img(L,'t4_768.png','After @ 768px')}{img(L,'t4_1024.png','After @ 1024px')}{img(L,'t4_1280.png','After @ 1280px')}{img(L,'t4_faculty.png','Faculty table-wrap on phone')}</div>"
    b += f"<div class='task'><h3>TASK 5: Testing (after)</h3>{code('comparison.txt', W/'Task5/comparison.txt')}{img(L,'t4_landscape.png','Landscape test')}{img(L,'t4_1024.png','Retest at 1024px')}</div>"
    b += """
<h2>5. Critical Thinking Questions</h2>
<div class="answer"><strong>1. Why is the viewport meta tag necessary?</strong><br>
Without it, mobile browsers assume ~980px width and scale the page down, so media queries never match the real device width.</div>
<div class="answer"><strong>2. Mobile-first vs desktop-first</strong><br>
Mobile-first writes base styles for small screens and adds complexity with min-width queries. Desktop-first starts wide and uses max-width to simplify — mobile-first usually downloads less CSS on phones.</div>
<div class="answer"><strong>3. What does clamp(1rem, 2.5vw, 2rem) do?</strong><br>
It sets a fluid size preferred at 2.5vw, but never smaller than 1rem or larger than 2rem.</div>
<div class="answer"><strong>4. Preventing wide tables from breaking mobile layout</strong><br>
Wrap the table in a container with overflow-x: auto (e.g. .table-wrap) so users can scroll horizontally inside the wrapper without page-level overflow.</div>
<h2>6. Conclusion</h2>
<p>I practised mobile-first media queries, fluid media/typography, audited a fixed layout, rebuilt a department site with hamburger nav and breakpoints, and verified it across phone, tablet and desktop widths.</p>
"""
    return doc("398 Lab 09 Report", b)


def build10() -> str:
    L = "Lab10"
    W = WEB / "Lab10"
    b = cover("10", "JavaScript Fundamentals: Calculator, Grade Calculator and a Simple Interactive Page")
    b += "<h2>3. Laboratory Tasks</h2>"
    b += f"<div class='task'><h3>TASK 1: Temperature Converter</h3>{code('temp.html', W/'Task1/temp.html')}{img(L,'t1_temp.png','Converting 37 °C to Fahrenheit')}</div>"
    b += f"<div class='task'><h3>TASK 2: Even/Odd Checker and Multiplication Table</h3>{code('evenodd.html', W/'Task2/evenodd.html')}{img(L,'t2_evenodd.png','Number 7 — ODD + table 1–10')}</div>"
    b += "<h2>4. Conceptual Student Tasks</h2>"
    b += f"<div class='task'><h3>TASK 3: Console warm-up (basics.js)</h3>{code('js/basics.js', W/'Task3/js/basics.js')}{img(L,'t3_basics.png','basics.js outputs mirrored / Console')}</div>"
    b += f"<div class='task'><h3>TASK 4: Calculator</h3>{code('calculator.html', W/'Task4/calculator.html')}{img(L,'t4_calc.png','12 × 4 = 48 with error handling')}</div>"
    b += f"<div class='task'><h3>TASK 5: Grade calculator</h3>{code('grade.html', W/'Task5/grade.html')}{img(L,'t5_grade.png','Ali total/percentage/grade PASS')}</div>"
    b += f"<div class='task'><h3>TASK 6: Simple interactive page</h3>{code('interactive.html', W/'Task6/interactive.html')}{img(L,'t6_interactive.png','Greeting, theme toggle, counter')}</div>"
    b += """
<h2>5. Critical Thinking Questions</h2>
<div class="answer"><strong>1. Why does '10' + 5 give '105'? How do you fix it?</strong><br>
+ concatenates when one operand is a string. Convert with Number('10') + 5 (or parseInt/parseFloat) to get 15.</div>
<div class="answer"><strong>2. let, const and var</strong><br>
let is block-scoped and reassignable; const is block-scoped and not reassignable; var is function-scoped and should be avoided.</div>
<div class="answer"><strong>3. Why prefer === over ==?</strong><br>
=== compares value and type without coercion; == can produce surprising results (e.g. 5 == '5').</div>
<div class="answer"><strong>4. How do you set a breakpoint in Chrome DevTools?</strong><br>
Open Sources, open the script file, click the line number gutter to set a breakpoint, then reload/run and step through while watching variables.</div>
<h2>6. Conclusion</h2>
<p>I practised variables, operators, conditionals and loops; built temperature, calculator and grade tools that talk to the DOM; and created an interactive page with greeting, theme toggle and counter.</p>
"""
    return doc("398 Lab 10 Report", b)


def build11() -> str:
    L = "Lab11"
    W = WEB / "Lab11"
    b = cover("11", "JavaScript Functions, Arrays and Objects: Student Marks / Result Application")
    b += "<h2>3. Laboratory Tasks</h2>"
    b += f"<div class='task'><h3>TASK 1: Shopping Cart with Array Methods</h3>{code('cart.js', W/'Task1/cart.js')}{img(L,'t1_cart.png','map/filter/reduce/find cart results')}</div>"
    b += f"<div class='task'><h3>TASK 2: Rendering an Array into an HTML Table</h3>{code('students.html', W/'Task2/students.html')}{img(L,'t2_all.png','All students on load')}{img(L,'t2_passed.png','Show passed (marks ≥ 50)')}</div>"
    b += "<h2>4. Conceptual Student Tasks</h2>"
    b += f"<div class='task'><h3>TASK 3: Function library</h3>{code('functions.js', W/'Task3/functions.js')}{img(L,'t3_functions.png','Function test outputs')}</div>"
    b += f"<div class='task'><h3>TASK 4: Array operations</h3>{code('arrays.js', W/'Task4/arrays.js')}{img(L,'t4_arrays.png','marks array stats and transforms')}</div>"
    b += f"<div class='task'><h3>TASK 5: Student result application</h3>{code('result.js', W/'Task5/result.js')}{code('result.html', W/'Task5/result.html')}{img(L,'t5_all.png','Full result sheet + stats')}{img(L,'t5_sorted.png','Sorted by percentage')}{img(L,'t5_passed.png','Only passed; failed rows red')}</div>"
    b += """
<h2>5. Critical Thinking Questions</h2>
<div class="answer"><strong>1. Function declaration vs arrow function</strong><br>
Declarations are hoisted and have their own this. Arrow functions are expressions (not hoisted the same way), have concise syntax, and lexically inherit this.</div>
<div class="answer"><strong>2. map vs forEach</strong><br>
forEach runs a side-effect loop and returns undefined. map returns a new array of transformed values.</div>
<div class="answer"><strong>3. Why [10, 9, 100].sort() gives [10, 100, 9]?</strong><br>
Default sort converts to strings and compares lexicographically. Use .sort((a,b)=>a-b) for numeric order.</div>
<div class="answer"><strong>4. Explain reduce with an example</strong><br>
reduce accumulates array values into one result. Example: [10,20,30].reduce((sum,n)=>sum+n,0) → 60.</div>
<h2>6. Conclusion</h2>
<p>I practised functions and scope, array methods (map/filter/reduce/find), objects, and built a result sheet that renders, sorts and filters student records with class statistics.</p>
"""
    return doc("398 Lab 11 Report", b)


def to_pdf(html_path: Path, pdf_path: Path) -> None:
    subprocess.run(
        [CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={pdf_path}", html_path.resolve().as_uri()],
        check=True,
        capture_output=True,
    )


def zip_lab(lab: str, num: str) -> None:
    ZIPS.mkdir(parents=True, exist_ok=True)
    z = ZIPS / f"398_Lab{num}.zip"
    if z.exists():
        z.unlink()
    subprocess.run(["zip", "-r", str(z), lab, "-x", "*.DS_Store"], cwd=str(WEB), check=True, capture_output=True)
    print("zip", z.name, z.stat().st_size)


def main():
    capture()
    REPORTS.mkdir(parents=True, exist_ok=True)
    builders = [("09", build09), ("10", build10), ("11", build11)]
    for num, fn in builders:
        h = REPORTS / f"398_Lab{num}.html"
        p = PDFS / f"398_Lab{num}.pdf"
        h.write_text(fn(), encoding="utf-8")
        to_pdf(h, p)
        print("pdf", p.name, p.stat().st_size)
        zip_lab(f"Lab{num}", num)

    guide = PDFS / "UPLOAD_THESE.txt"
    text = guide.read_text(encoding="utf-8") if guide.exists() else ""
    extra = "\n\nLabs 09–11 added:\n  398_Lab09.pdf / 398_Lab10.pdf / 398_Lab11.pdf\n  zips/398_Lab09.zip … 398_Lab11.zip\n"
    if "398_Lab09.pdf" not in text:
        guide.write_text(text.rstrip() + extra, encoding="utf-8")


if __name__ == "__main__":
    main()
