#!/usr/bin/env python3
"""Screenshots + teal-card PDFs for Laiba Butt Labs 09–11."""
from __future__ import annotations

import html
import http.server
import socketserver
import subprocess
import threading
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
WEB = ROOT / "WebLab"
SHOTS = ROOT / "screenshots"
REPORTS = ROOT / "reports"
PDFS = ROOT / "pdfs"
ZIPS = ROOT / "zips"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
PORT = 8771
NAME, ROLL, SECTION = "Laiba Butt", "266", "A"

BAR = """
(() => {
  const bar = document.createElement('div');
  bar.style.cssText = 'position:fixed;top:0;left:0;right:0;height:38px;background:#134e4a;color:#ecfdf5;display:flex;align-items:center;padding:0 10px;font:12px Calibri,Arial,sans-serif;z-index:999999;';
  const url = document.createElement('div');
  url.style.cssText = 'flex:1;background:#042f2e;border-radius:8px;padding:5px 12px;overflow:hidden;white-space:nowrap;text-overflow:ellipsis;';
  url.textContent = location.href;
  bar.appendChild(url);
  document.documentElement.style.paddingTop = '38px';
  document.body.prepend(bar);
})();
"""

CSS = """
@page { size: A4; margin: 14mm 12mm; }
body { font-family: Calibri, Arial, Helvetica, sans-serif; font-size: 10.5pt; line-height: 1.4; color: #134e4a; margin: 0; }
.band { background: #0f766e; color: #ecfdf5; padding: 14px 18px; margin: -2mm -2mm 18px -2mm; }
.band h1 { margin: 0; font-size: 16pt; color: #fff; border: 0; padding: 0; }
.band .sub { opacity: .9; font-size: 10pt; margin-top: 4px; }
.student { background: #f0fdfa; border: 1px solid #99f6e4; border-radius: 10px; padding: 10px 14px; margin-bottom: 18px; display: grid; grid-template-columns: 1fr 1fr; gap: 4px 18px; }
.student strong { color: #0f766e; }
h2 { font-size: 13pt; color: #0f766e; border-left: 5px solid #0f766e; padding-left: 10px; margin: 1.3rem 0 .7rem; }
.card { background: #fff; border: 1px solid #99f6e4; border-radius: 12px; margin: .9rem 0 1.1rem; overflow: hidden; page-break-inside: avoid; }
.card-head { background: #ccfbf1; color: #0f766e; font-weight: 700; padding: 8px 12px; font-size: 11pt; }
.card-body { padding: 10px 12px 12px; }
.label { display: inline-block; background: #0f766e; color: #fff; font-size: 8pt; text-transform: uppercase; padding: 2px 8px; border-radius: 999px; margin: 8px 0 4px; }
.src-wrap { border: 1px solid #134e4a; border-radius: 8px; overflow: hidden; margin: 6px 0 10px; }
.src-bar { background: #134e4a; color: #99f6e4; font: 8.5pt/1.3 ui-monospace, Menlo, Consolas, monospace; padding: 5px 10px; }
.src-wrap pre { margin: 0; background: #042f2e; color: #ecfdf5; padding: 10px; font: 8pt/1.35 ui-monospace, Menlo, Consolas, monospace; white-space: pre-wrap; word-break: break-word; }
.shot { border: 1px solid #99f6e4; border-radius: 10px; overflow: hidden; margin: 8px 0; }
.shot img { display: block; width: 100%; height: auto; }
.shot .cap { background: #0f766e; color: #ecfdf5; font-size: 8.5pt; padding: 5px 10px; margin: 0; }
dl.qa { margin: .4rem 0 1rem; }
dl.qa dt { font-weight: 700; color: #0f766e; margin-top: .65rem; }
dl.qa dd { margin: .2rem 0 0; color: #334155; }
.conclusion { background: #f0fdfa; border-left: 5px solid #f59e0b; padding: 10px 12px; border-radius: 0 8px 8px 0; }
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


def go(page, path, out, w=1100, h=800, extra=None):
    page.set_viewport_size({"width": w, "height": h})
    page.goto(f"http://127.0.0.1:{PORT}{path}", wait_until="domcontentloaded", timeout=60000)
    page.wait_for_timeout(300)
    page.evaluate(BAR)
    if extra:
        extra(page)
    page.screenshot(path=str(out), full_page=True)
    print("shot", out.name)


def capture():
    for lab in ("Lab_09", "Lab_10", "Lab_11"):
        (SHOTS / lab).mkdir(parents=True, exist_ok=True)
    httpd = start_server()
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome")
        page = browser.new_page()

        go(page, "/Lab_09/Task_01/features.html", SHOTS / "Lab_09/t1_phone.png", 375, 800)
        go(page, "/Lab_09/Task_01/features.html", SHOTS / "Lab_09/t1_desk.png", 1100, 700)
        go(page, "/Lab_09/Task_02/fluid.html", SHOTS / "Lab_09/t2_fluid.png", 375, 800)
        go(page, "/Lab_09/Task_03/before.html", SHOTS / "Lab_09/t3_360.png", 360, 700)
        go(page, "/Lab_09/Task_03/before.html", SHOTS / "Lab_09/t3_768.png", 768, 700)
        go(page, "/Lab_09/Task_03/before.html", SHOTS / "Lab_09/t3_1280.png", 1280, 700)
        go(page, "/Lab_09/Task_04/index.html", SHOTS / "Lab_09/t4_360.png", 360, 900)
        go(page, "/Lab_09/Task_04/index.html", SHOTS / "Lab_09/t4_768.png", 768, 800)
        go(page, "/Lab_09/Task_04/index.html", SHOTS / "Lab_09/t4_1024.png", 1024, 800)
        go(page, "/Lab_09/Task_04/index.html", SHOTS / "Lab_09/t4_1280.png", 1280, 800)
        go(page, "/Lab_09/Task_04/index.html", SHOTS / "Lab_09/t4_land.png", 800, 400)

        def burger(pg):
            if pg.locator(".burger").is_visible():
                pg.locator(".burger").click()
                pg.wait_for_timeout(180)

        go(page, "/Lab_09/Task_04/index.html", SHOTS / "Lab_09/t4_burger.png", 360, 700, burger)
        go(page, "/Lab_09/Task_04/faculty.html", SHOTS / "Lab_09/t4_faculty.png", 375, 700)

        go(page, "/Lab_10/Task_01/temp.html", SHOTS / "Lab_10/t1.png", 900, 700, lambda pg: (pg.fill("#celsius", "37"), pg.click("button"), pg.wait_for_timeout(120)))
        go(page, "/Lab_10/Task_02/parity.html", SHOTS / "Lab_10/t2.png", 900, 800, lambda pg: (pg.fill("#num", "7"), pg.click("button"), pg.wait_for_timeout(120)))
        go(page, "/Lab_10/Task_03/index.html", SHOTS / "Lab_10/t3.png", 900, 600)
        go(page, "/Lab_10/Task_04/calc.html", SHOTS / "Lab_10/t4.png", 900, 700, lambda pg: (pg.fill("#x", "12"), pg.fill("#y", "4"), pg.click("button:has-text('×')"), pg.wait_for_timeout(100)))
        go(page, "/Lab_10/Task_05/grades.html", SHOTS / "Lab_10/t5.png", 900, 900, lambda pg: (pg.click("button"), pg.wait_for_timeout(100)))
        go(page, "/Lab_10/Task_06/fun.html", SHOTS / "Lab_10/t6.png", 900, 700, lambda pg: (pg.click("button:has-text('+')"), pg.click("button:has-text('+')"), pg.wait_for_timeout(100)))

        go(page, "/Lab_11/Task_01/index.html", SHOTS / "Lab_11/t1.png", 900, 800)
        go(page, "/Lab_11/Task_02/table.html", SHOTS / "Lab_11/t2_all.png", 900, 700)
        go(page, "/Lab_11/Task_02/table.html", SHOTS / "Lab_11/t2_pass.png", 900, 700, lambda pg: (pg.click("button:has-text('Show passed')"), pg.wait_for_timeout(120)))
        go(page, "/Lab_11/Task_03/index.html", SHOTS / "Lab_11/t3.png", 900, 700)
        go(page, "/Lab_11/Task_04/index.html", SHOTS / "Lab_11/t4.png", 900, 700)
        go(page, "/Lab_11/Task_05/results.html", SHOTS / "Lab_11/t5_all.png", 1200, 900)
        go(page, "/Lab_11/Task_05/results.html", SHOTS / "Lab_11/t5_sort.png", 1200, 900, lambda pg: (pg.click("button:has-text('Sort by percentage')"), pg.wait_for_timeout(120)))
        go(page, "/Lab_11/Task_05/results.html", SHOTS / "Lab_11/t5_pass.png", 1200, 900, lambda pg: (pg.click("button:has-text('Show only passed')"), pg.wait_for_timeout(120)))

        browser.close()
    httpd.shutdown()


def read(p: Path) -> str:
    return p.read_text(encoding="utf-8", errors="replace") if p.exists() else f"[missing {p}]"


def src(label: str, path: Path) -> str:
    return f"<div class='label'>Source</div><div class='src-wrap'><div class='src-bar'>Source · {html.escape(label)}</div><pre>{html.escape(read(path))}</pre></div>"


def shot(lab: str, name: str, caption: str) -> str:
    p = SHOTS / lab / name
    if not p.exists():
        return f"<p><em>Missing {name}</em></p>"
    return f"<div class='label'>Output</div><figure class='shot'><img src='{p.resolve().as_uri()}' alt='{html.escape(caption)}'><p class='cap'>{html.escape(caption)}</p></figure>"


def card(title: str, *parts: str) -> str:
    return f"<section class='card'><div class='card-head'>{html.escape(title)}</div><div class='card-body'>{''.join(parts)}</div></section>"


def cover(lab: str, title: str) -> str:
    return f"""
<div class="band"><h1>Laboratory Manual {lab}</h1>
<div class="sub">Lahore Garrison University · Department of Computer Science · CDE6501</div>
<div class="sub">{html.escape(title)}</div></div>
<div class="student">
<div><strong>Name</strong><br>{NAME}</div>
<div><strong>Roll No.</strong><br>{ROLL}</div>
<div><strong>Section</strong><br>{SECTION}</div>
<div><strong>Instructor</strong><br>Areeb-ur-Rehman</div>
</div>"""


def doc(title: str, body: str) -> str:
    return f"<!DOCTYPE html><html lang='en'><head><meta charset='UTF-8'><title>{html.escape(title)}</title><style>{CSS}</style></head><body>{body}</body></html>"


def build09() -> str:
    W, L = WEB / "Lab_09", "Lab_09"
    b = cover("09", "Responsive Web Design: Media Queries, Mobile-First CSS and Device Emulation")
    b += "<h2>Laboratory Tasks</h2>"
    b += card("Task 01 — Mobile-first features", src("features.html", W / "Task_01/features.html"), shot(L, "t1_phone.png", "375px · 1 column"), shot(L, "t1_desk.png", "1100px · 3 columns"))
    b += card("Task 02 — Fluid media & tables", src("fluid.html", W / "Task_02/fluid.html"), shot(L, "t2_fluid.png", "Phone: image scales, table scrolls in wrapper"))
    b += "<h2>Conceptual Student Tasks</h2>"
    b += card("Task 03 — Audit before", src("issues.txt", W / "Task_03/issues.txt"), shot(L, "t3_360.png", "Before @360"), shot(L, "t3_768.png", "Before @768"), shot(L, "t3_1280.png", "Before @1280"))
    b += card("Task 04 — Responsive rebuild", src("responsive.css", W / "Task_04/css/responsive.css"), src("index.html", W / "Task_04/index.html"), shot(L, "t4_360.png", "After @360"), shot(L, "t4_burger.png", "Burger open"), shot(L, "t4_768.png", "After @768"), shot(L, "t4_1024.png", "After @1024"), shot(L, "t4_1280.png", "After @1280"), shot(L, "t4_faculty.png", "Faculty table-wrap"))
    b += card("Task 05 — Retest", src("after-check.txt", W / "Task_05/after-check.txt"), shot(L, "t4_land.png", "Landscape check"))
    b += """
<h2>Critical Thinking Questions</h2>
<dl class="qa">
<dt>Q1. Why is the viewport meta tag necessary?</dt>
<dd>Mobile browsers otherwise assume ~980px and shrink the page, so media queries never match real widths.</dd>
<dt>Q2. Mobile-first vs desktop-first</dt>
<dd>Mobile-first starts simple and adds rules with min-width; desktop-first starts wide and peels features with max-width. Mobile-first usually ships less CSS to phones.</dd>
<dt>Q3. What does clamp(1rem, 2.5vw, 2rem) do?</dt>
<dd>Preferred size is 2.5vw, but never below 1rem or above 2rem.</dd>
<dt>Q4. How do you stop a wide table breaking mobile layout?</dt>
<dd>Wrap it in overflow-x:auto (e.g. .table-wrap) so only the table scrolls horizontally.</dd>
</dl>
<h2>Conclusion</h2>
<div class="conclusion">I audited a rigid layout, rebuilt a teal mobile-first site with hamburger navigation and breakpoints, and verified fluid images/tables from phone to desktop.</div>
"""
    return doc("266 Lab Manual 09", b)


def build10() -> str:
    W, L = WEB / "Lab_10", "Lab_10"
    b = cover("10", "JavaScript Fundamentals: Calculator, Grade Calculator and Interactive Page")
    b += "<h2>Laboratory Tasks</h2>"
    b += card("Task 01 — Temperature converter", src("temp.html", W / "Task_01/temp.html"), shot(L, "t1.png", "37 °C converted"))
    b += card("Task 02 — Parity + table", src("parity.html", W / "Task_02/parity.html"), shot(L, "t2.png", "7 is ODD + times table"))
    b += "<h2>Conceptual Student Tasks</h2>"
    b += card("Task 03 — Console warm-up", src("warm-up.js", W / "Task_03/js/warm-up.js"), shot(L, "t3.png", "Warm-up outputs"))
    b += card("Task 04 — Calculator", src("calc.html", W / "Task_04/calc.html"), shot(L, "t4.png", "12 × 4 with validation"))
    b += card("Task 05 — Grade helper", src("grades.html", W / "Task_05/grades.html"), shot(L, "t5.png", "Sara percentage & grade"))
    b += card("Task 06 — Interactive page", src("fun.html", W / "Task_06/fun.html"), shot(L, "t6.png", "Greeting, theme, counter"))
    b += """
<h2>Critical Thinking Questions</h2>
<dl class="qa">
<dt>Q1. Why does '10' + 5 give '105'?</dt>
<dd>The + operator concatenates when a string is involved. Use Number('10') + 5 to get 15.</dd>
<dt>Q2. let vs const vs var</dt>
<dd>let is block-scoped and reassignable; const is block-scoped and fixed; var is function-scoped and outdated.</dd>
<dt>Q3. Why prefer ===?</dt>
<dd>It checks value and type without coercion, avoiding surprises like 5 == '5'.</dd>
<dt>Q4. Setting a breakpoint</dt>
<dd>Open Sources, open the file, click the line gutter, reload, then step while watching variables.</dd>
</dl>
<h2>Conclusion</h2>
<div class="conclusion">I practised JS basics, built converters/calculators that update the DOM, and shipped an interactive page with greeting, theme toggle and counter.</div>
"""
    return doc("266 Lab Manual 10", b)


def build11() -> str:
    W, L = WEB / "Lab_11", "Lab_11"
    b = cover("11", "Functions, Arrays and Objects: Student Marks / Result Application")
    b += "<h2>Laboratory Tasks</h2>"
    b += card("Task 01 — Shopping cart", src("cart.js", W / "Task_01/cart.js"), shot(L, "t1.png", "map/filter/reduce/find results"))
    b += card("Task 02 — Render table", src("table.html", W / "Task_02/table.html"), shot(L, "t2_all.png", "All students"), shot(L, "t2_pass.png", "Passed only"))
    b += "<h2>Conceptual Student Tasks</h2>"
    b += card("Task 03 — Function library", src("lib.js", W / "Task_03/lib.js"), shot(L, "t3.png", "Library tests"))
    b += card("Task 04 — Array ops", src("marks.js", W / "Task_04/marks.js"), shot(L, "t4.png", "Marks stats"))
    b += card("Task 05 — Result sheet", src("results.js", W / "Task_05/results.js"), src("results.html", W / "Task_05/results.html"), shot(L, "t5_all.png", "Full sheet"), shot(L, "t5_sort.png", "Sorted by %"), shot(L, "t5_pass.png", "Passed only · failed rows red"))
    b += """
<h2>Critical Thinking Questions</h2>
<dl class="qa">
<dt>Q1. Declaration vs arrow function</dt>
<dd>Declarations are hoisted and have their own this; arrows are concise expressions with lexical this.</dd>
<dt>Q2. map vs forEach</dt>
<dd>forEach is for side effects and returns undefined; map returns a new transformed array.</dd>
<dt>Q3. Why [10, 9, 100].sort() is wrong numerically?</dt>
<dd>Default sort is lexicographic on strings. Use (a,b)=>a-b for numbers.</dd>
<dt>Q4. reduce example</dt>
<dd>[10,20,30].reduce((sum,n)=>sum+n,0) accumulates to 60.</dd>
</dl>
<h2>Conclusion</h2>
<div class="conclusion">I practised functions, array methods and objects, then built a teal result sheet that renders, sorts and filters student records with class statistics.</div>
"""
    return doc("266 Lab Manual 11", b)


def to_pdf(html_path: Path, pdf_path: Path) -> None:
    subprocess.run(
        [CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={pdf_path}", html_path.resolve().as_uri()],
        check=True,
        capture_output=True,
    )


def zip_lab(folder: str, num: str) -> None:
    ZIPS.mkdir(parents=True, exist_ok=True)
    z = ZIPS / f"266_Lab{num}.zip"
    if z.exists():
        z.unlink()
    subprocess.run(["zip", "-r", str(z), folder, "-x", "*.DS_Store"], cwd=str(WEB), check=True, capture_output=True)
    print("zip", z.name, z.stat().st_size)


def main():
    capture()
    REPORTS.mkdir(parents=True, exist_ok=True)
    PDFS.mkdir(parents=True, exist_ok=True)
    for num, fn, folder in [("09", build09, "Lab_09"), ("10", build10, "Lab_10"), ("11", build11, "Lab_11")]:
        h = REPORTS / f"266_LabManual_{num}.html"
        p = PDFS / f"266_LabManual_{num}.pdf"
        h.write_text(fn(), encoding="utf-8")
        to_pdf(h, p)
        print("pdf", p.name, p.stat().st_size)
        zip_lab(folder, num)

    guide = ROOT / "UPLOAD_THESE.txt"
    text = guide.read_text(encoding="utf-8") if guide.exists() else "Laiba Butt — Roll 266 — Section A\n"
    if "266_LabManual_09.pdf" not in text:
        guide.write_text(
            text.rstrip()
            + "\n\nLabs 09–11 (teal card layout):\n"
            + "  pdfs/266_LabManual_09.pdf\n  pdfs/266_LabManual_10.pdf\n  pdfs/266_LabManual_11.pdf\n"
            + "  zips/266_Lab09.zip … 266_Lab11.zip\n",
            encoding="utf-8",
        )


if __name__ == "__main__":
    main()
