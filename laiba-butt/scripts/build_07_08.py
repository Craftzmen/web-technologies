#!/usr/bin/env python3
"""Screenshots + teal-card PDFs for Laiba Butt Labs 07–08."""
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
PORT = 8772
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


def hover_product(page):
    page.locator(".shop-card").hover()
    page.wait_for_timeout(200)


def open_burger(page):
    if page.locator(".burger").is_visible():
        page.locator(".burger").click()
        page.wait_for_timeout(180)


def capture():
    for lab in ("Lab_07", "Lab_08"):
        (SHOTS / lab).mkdir(parents=True, exist_ok=True)
    httpd = start_server()
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome")
        page = browser.new_page()

        go(page, "/Lab_07/Task_01/box.html", SHOTS / "Lab_07/t1.png", 1000, 850)
        go(page, "/Lab_07/Task_02/product.html", SHOTS / "Lab_07/t2.png", 900, 700, hover_product)
        go(page, "/Lab_07/Task_03/experiment.html", SHOTS / "Lab_07/t3.png", 900, 900)
        go(page, "/Lab_07/Task_04/profile.html", SHOTS / "Lab_07/t4.png", 900, 700)
        go(page, "/Lab_07/Task_05/modules.html", SHOTS / "Lab_07/t5.png", 1200, 900)
        go(page, "/Lab_07/Task_06/site.html", SHOTS / "Lab_07/t6.png", 1100, 1000)

        go(page, "/Lab_08/Task_01/navbar.html", SHOTS / "Lab_08/t1.png", 1100, 800)
        go(page, "/Lab_08/Task_02/photos.html", SHOTS / "Lab_08/t2.png", 1100, 900)
        go(page, "/Lab_08/Task_03/flex-lab.html", SHOTS / "Lab_08/t3.png", 900, 1100)
        go(page, "/Lab_08/Task_04/responsive-nav.html", SHOTS / "Lab_08/t4_desk.png", 1100, 700)
        go(page, "/Lab_08/Task_04/responsive-nav.html", SHOTS / "Lab_08/t4_mob.png", 375, 700, open_burger)
        go(page, "/Lab_08/Task_05/program-grid.html", SHOTS / "Lab_08/t5.png", 1200, 900)
        go(page, "/Lab_08/Task_06/dashboard.html", SHOTS / "Lab_08/t6_desk.png", 1100, 800)
        go(page, "/Lab_08/Task_06/dashboard.html", SHOTS / "Lab_08/t6_mob.png", 375, 900)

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


def build07() -> str:
    W, L = WEB / "Lab_07", "Lab_07"
    b = cover("07", "Box Model, Cards and Page Layout")
    b += "<h2>Laboratory Tasks</h2>"
    b += card("Task 01 — Box model layers", src("box.html", W / "Task_01/box.html"), shot(L, "t1.png", "Margin/padding/border/content diagram + content-box vs border-box"))
    b += card("Task 02 — Product card with badge", src("product.html", W / "Task_02/product.html"), shot(L, "t2.png", "CS Lab Essentials card with NEW ribbon and hover lift"))
    b += card("Task 03 — Box model experiment", src("experiment.html", W / "Task_03/experiment.html"), shot(L, "t3.png", "Measured widths and margin collapse demo"))
    b += card("Task 04 — Profile card", src("profile.html", W / "Task_04/profile.html"), shot(L, "t4.png", "Laiba Butt profile with social links"))
    b += card("Task 05 — Course / module cards", src("modules.html", W / "Task_05/modules.html"), shot(L, "t5.png", "Six teal module cards inline-block layout"))
    b += card("Task 06 — Basic page layout", src("site.html", W / "Task_06/site.html"), shot(L, "t6.png", "Sticky header, hero, floats, fixed back-to-top"))
    b += """
<h2>Critical Thinking Questions</h2>
<dl class="qa">
<dt>Q1. Differentiate content, padding, border and margin.</dt>
<dd>Content is the inner area for text/media. Padding is transparent space inside the border. Border draws the edge. Margin is space outside the border separating this box from siblings.</dd>
<dt>Q2. What does box-sizing: border-box do?</dt>
<dd>It includes padding and border in the element’s width/height so setting width:300px makes the outer box 300px instead of growing with padding/border.</dd>
<dt>Q3. Why might a card look bigger than its width value?</dt>
<dd>With content-box (default), padding, border and even margin add to the declared width; shadows and transforms can also make it appear larger without changing layout width.</dd>
<dt>Q4. How do you centre a block element horizontally?</dt>
<dd>Give it a defined width and set margin-left and margin-right to auto (often margin: 0 auto on a block). Flex/grid parents can also centre with justify-content.</dd>
</dl>
<h2>Conclusion</h2>
<div class="conclusion">I visualised the box model layers, built teal product and profile cards, compared content-box vs border-box, laid out module cards, and assembled a sticky-header page with floated columns.</div>
"""
    return doc("266 Lab Manual 07", b)


def build08() -> str:
    W, L = WEB / "Lab_08", "Lab_08"
    b = cover("08", "Flexbox and CSS Grid Layout")
    b += "<h2>Laboratory Tasks</h2>"
    b += card("Task 01 — Flex navigation & centring", src("navbar.html", W / "Task_01/navbar.html"), shot(L, "t1.png", "Navbar space-between + centred hero tile"))
    b += card("Task 02 — Photo gallery (Grid)", src("photos.html", W / "Task_02/photos.html"), shot(L, "t2.png", "auto-fit minmax gallery with wide featured cell"))
    b += card("Task 03 — Flexbox playground", src("flex-lab.html", W / "Task_03/flex-lab.html"), shot(L, "t3.png", "justify, align, column and wrap demos"))
    b += card("Task 04 — Responsive navigation", src("responsive-nav.html", W / "Task_04/responsive-nav.html"), shot(L, "t4_desk.png", "Desktop horizontal links"), shot(L, "t4_mob.png", "Mobile hamburger menu open"))
    b += card("Task 05 — Card layout with Grid", src("program-grid.html", W / "Task_05/program-grid.html"), shot(L, "t5.png", "auto-fit program cards with featured span"))
    b += card("Task 06 — Full page grid-template-areas", src("dashboard.html", W / "Task_06/dashboard.html"), shot(L, "t6_desk.png", "Desktop areas: head | side+main"), shot(L, "t6_mob.png", "Stacked areas on narrow viewport"))
    b += """
<h2>Critical Thinking Questions</h2>
<dl class="qa">
<dt>Q1. Flexbox vs Grid — when to use each?</dt>
<dd>Flexbox excels at one-dimensional distribution (rows OR columns): nav bars, toolbars, centring. Grid excels at two-dimensional layouts: galleries, dashboards, explicit rows and columns or template areas.</dd>
<dt>Q2. What does justify-content: space-between do?</dt>
<dd>It spreads flex items along the main axis with equal free space between them; first and last items sit flush with the edges.</dd>
<dt>Q3. What does grid-template-columns: repeat(3, 1fr) mean?</dt>
<dd>It creates three equal columns that each receive one fraction of leftover space, so they share width evenly in the grid container.</dd>
<dt>Q4. How do media queries change a flex/grid layout?</dt>
<dd>They swap flex-direction, justify rules, grid-template-columns/areas, or visibility (e.g. hamburger) at breakpoints so one HTML adapts to screen size.</dd>
</dl>
<h2>Conclusion</h2>
<div class="conclusion">I practised Flexbox alignment and wrapping, built responsive navigation without JavaScript, composed galleries and program cards with CSS Grid, and finished with a grid-template-areas dashboard that reflows on mobile.</div>
"""
    return doc("266 Lab Manual 08", b)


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
    for num, fn, folder in [("07", build07, "Lab_07"), ("08", build08, "Lab_08")]:
        h = REPORTS / f"266_LabManual_{num}.html"
        p = PDFS / f"266_LabManual_{num}.pdf"
        h.write_text(fn(), encoding="utf-8")
        to_pdf(h, p)
        print("pdf", p.name, p.stat().st_size)
        zip_lab(folder, num)

    guide = ROOT / "UPLOAD_THESE.txt"
    text = guide.read_text(encoding="utf-8") if guide.exists() else "Laiba Butt — Roll 266 — Section A\n"
    for line in ("266_LabManual_07.pdf", "266_LabManual_08.pdf"):
        if line not in text:
            text = text.rstrip() + f"\n  pdfs/{line}\n"
    if "266_Lab07.zip" not in text:
        text = text.rstrip() + "\n  zips/266_Lab07.zip … 266_Lab08.zip\n"
    guide.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()