#!/usr/bin/env python3
"""Capture Lab08 screenshots and build 398_Lab08.pdf for Abdullah Imran."""
from __future__ import annotations

import html
import http.server
import socketserver
import subprocess
import threading
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
WEB = ROOT / "labs" / "WebLab" / "Lab08"
SHOTS = ROOT / "submissions" / "screenshots" / "Lab08"
REPORTS = ROOT / "submissions" / "reports"
PDF = ROOT / "submissions" / "398_Lab08.pdf"
ZIP = ROOT / "submissions" / "zips" / "398_Lab08.zip"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
PORT = 8768
NAME, ROLL, SECTION = "Abdullah Imran", "398", "A"

BAR = """
(() => {
  const bar = document.createElement('div');
  bar.style.cssText = 'position:fixed;top:0;left:0;right:0;height:40px;background:#e8eaed;border-bottom:1px solid #dadce0;display:flex;align-items:center;padding:0 12px;font:13px/1.2 system-ui,sans-serif;z-index:999999;box-sizing:border-box;';
  const url = document.createElement('div');
  url.style.cssText = 'flex:1;background:#fff;border:1px solid #dadce0;border-radius:16px;padding:6px 14px;color:#202124;overflow:hidden;white-space:nowrap;text-overflow:ellipsis;';
  url.textContent = location.href;
  bar.appendChild(url);
  document.documentElement.style.paddingTop = '40px';
  document.body.prepend(bar);
})();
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


def shot_page(page, path: str, out: Path, width: int = 1100, height: int = 800, full=True, extra=None):
    page.set_viewport_size({"width": width, "height": height})
    page.goto(f"http://127.0.0.1:{PORT}{path}", wait_until="domcontentloaded", timeout=60000)
    page.wait_for_timeout(300)
    page.evaluate(BAR)
    if extra:
        extra(page)
    page.screenshot(path=str(out), full_page=full)
    print("shot", out.name)


def capture():
    SHOTS.mkdir(parents=True, exist_ok=True)
    httpd = start_server()
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome")
        page = browser.new_page()

        shot_page(page, "/Task1/flex.html", SHOTS / "task1_flex.png")
        shot_page(page, "/Task2/gallery.html", SHOTS / "task2_gallery_wide.png", width=1000, height=700)
        shot_page(page, "/Task2/gallery.html", SHOTS / "task2_gallery_narrow.png", width=480, height=800)

        # Task 3 — six labelled region screenshots of the playground
        page.set_viewport_size({"width": 900, "height": 900})
        page.goto(f"http://127.0.0.1:{PORT}/Task3/playground.html", wait_until="domcontentloaded")
        page.wait_for_timeout(250)
        page.evaluate(BAR)
        for sid, name in [
            ("jc-between", "task3_space_between.png"),
            ("jc-center", "task3_center.png"),
            ("jc-evenly", "task3_space_evenly.png"),
            ("ai-center", "task3_align_center.png"),
            ("fd-column", "task3_column.png"),
            ("fw-wrap", "task3_wrap.png"),
        ]:
            page.locator(f"#{sid}").screenshot(path=str(SHOTS / name))
            print("shot", name)
        page.screenshot(path=str(SHOTS / "task3_full.png"), full_page=True)

        shot_page(page, "/Task4/navbar.html", SHOTS / "task4_nav_desktop.png", width=1100, height=500)

        def open_menu(pg):
            pg.locator(".hamburger").click()
            pg.wait_for_timeout(200)

        shot_page(
            page,
            "/Task4/navbar.html",
            SHOTS / "task4_nav_mobile.png",
            width=390,
            height=700,
            extra=open_menu,
        )

        shot_page(page, "/Task5/cards.html", SHOTS / "task5_cards_wide.png", width=1100, height=900)
        shot_page(page, "/Task5/cards.html", SHOTS / "task5_cards_mid.png", width=600, height=1100)
        shot_page(page, "/Task5/cards.html", SHOTS / "task5_cards_narrow.png", width=360, height=1400)

        shot_page(page, "/Task6/page.html", SHOTS / "task6_page_desktop.png", width=1100, height=700)
        shot_page(page, "/Task6/page.html", SHOTS / "task6_page_mobile.png", width=390, height=900)

        # Simulated Grid overlay note screenshot
        page.set_viewport_size({"width": 1100, "height": 700})
        page.goto(f"http://127.0.0.1:{PORT}/Task6/page.html", wait_until="domcontentloaded")
        page.evaluate(BAR)
        page.evaluate(
            """() => {
              const overlay = document.createElement('div');
              overlay.style.cssText = 'position:fixed;inset:40px 10px 10px;pointer-events:none;z-index:999998;border:2px solid #0ea5e9;box-shadow:inset 250px 0 0 rgba(14,165,233,.12), inset 0 56px 0 rgba(14,165,233,.12), inset 0 -48px 0 rgba(14,165,233,.12);';
              const tag = document.createElement('div');
              tag.style.cssText = 'position:fixed;top:48px;left:16px;background:#0ea5e9;color:#fff;font:12px Arial;padding:4px 8px;border-radius:4px;z-index:999999;';
              tag.textContent = 'DevTools Grid overlay (simulated) · .page tracks';
              document.body.appendChild(overlay);
              document.body.appendChild(tag);
            }"""
        )
        page.screenshot(path=str(SHOTS / "task6_grid_overlay.png"), full_page=True)
        print("shot task6_grid_overlay.png")

        browser.close()
    httpd.shutdown()


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def code(title: str, path: Path) -> str:
    return f"<h4>{html.escape(title)}</h4><pre class='code'>{html.escape(read(path))}</pre>"


def img(name: str, caption: str) -> str:
    p = SHOTS / name
    if not p.exists():
        return f"<p><em>Missing: {html.escape(name)}</em></p>"
    return (
        f"<figure class='shot'><img src='{p.resolve().as_uri()}' alt='{html.escape(caption)}'>"
        f"<p class='cap'>{html.escape(caption)}</p></figure>"
    )


def build_html() -> str:
    body = f"""
<div class="cover">
  <div class="uni">Lahore Garrison University</div>
  <div>Department of Computer Science</div>
  <p><strong>Web Development Technologies · CDE6501</strong></p>
  <h1>Laboratory Manual 8</h1>
  <p>Flexbox and CSS Grid: Responsive Navigation Bar and Card-Based Layouts</p>
  <div class="meta">
    <table>
      <tr><td><strong>Name</strong></td><td>{NAME}</td></tr>
      <tr><td><strong>Roll No.</strong></td><td>{ROLL}</td></tr>
      <tr><td><strong>Section</strong></td><td>{SECTION}</td></tr>
      <tr><td><strong>Instructor</strong></td><td>Areeb-ur-Rehman</td></tr>
    </table>
  </div>
</div>

<h2>3. Laboratory Tasks</h2>
<div class="task">
  <h3>TASK 1: Navigation Bar and Centring with Flexbox</h3>
  {code("flex.html", WEB / "Task1/flex.html")}
  {img("task1_flex.png", "Navbar with space-between + centred box")}
</div>
<div class="task">
  <h3>TASK 2: Photo Gallery with CSS Grid</h3>
  {code("gallery.html", WEB / "Task2/gallery.html")}
  {img("task2_gallery_wide.png", "gallery.html at ~1000px (multiple columns, featured spans 2)")}
  {img("task2_gallery_narrow.png", "gallery.html at ~480px (columns wrap automatically)")}
</div>

<h2>4. Conceptual Student Tasks</h2>
<div class="task">
  <h3>TASK 3: Flexbox playground</h3>
  {code("playground.html", WEB / "Task3/playground.html")}
  {img("task3_space_between.png", "justify-content: space-between")}
  {img("task3_center.png", "justify-content: center")}
  {img("task3_space_evenly.png", "justify-content: space-evenly")}
  {img("task3_align_center.png", "align-items: center")}
  {img("task3_column.png", "flex-direction: column")}
  {img("task3_wrap.png", "flex-wrap with 10 boxes")}
</div>
<div class="task">
  <h3>TASK 4: Responsive navigation bar</h3>
  {code("navbar.html", WEB / "Task4/navbar.html")}
  {img("task4_nav_desktop.png", "Desktop navbar — logo left, links right, active highlight")}
  {img("task4_nav_mobile.png", "Mobile view (&lt;768px) — hamburger menu open")}
</div>
<div class="task">
  <h3>TASK 5: Card layout with Grid</h3>
  {code("cards.html", WEB / "Task5/cards.html")}
  {img("task5_cards_wide.png", "Wide: auto-fit cards, featured spans 2, buttons aligned via flex column")}
  {img("task5_cards_mid.png", "Medium width — fewer columns, no media query")}
  {img("task5_cards_narrow.png", "Narrow — single column wrap")}
</div>
<div class="task">
  <h3>TASK 6: Full page with grid-template-areas</h3>
  {code("page.html", WEB / "Task6/page.html")}
  {img("task6_page_desktop.png", "Desktop grid areas: header / sidebar+main / footer")}
  {img("task6_page_mobile.png", "Below 768px: stacked header → main → sidebar → footer")}
  {img("task6_grid_overlay.png", "Grid tracks visualised (DevTools-style overlay)")}
</div>

<h2>5. Critical Thinking Questions</h2>
<div class="answer"><strong>1. Differentiate between justify-content and align-items</strong><br>
<strong>justify-content</strong> aligns flex items along the main axis (e.g. horizontal in a row).
<strong>align-items</strong> aligns them along the cross axis (e.g. vertical in a row).</div>
<div class="answer"><strong>2. What does repeat(auto-fit, minmax(200px, 1fr)) do?</strong><br>
It creates as many columns as will fit, each at least 200px wide and sharing leftover space equally (1fr). Extra empty tracks collapse so items wrap responsively without media queries.</div>
<div class="answer"><strong>3. One layout best with Flexbox and one with Grid</strong><br>
Flexbox: a navigation bar or button group in a single row.
Grid: a full page layout or photo gallery controlling rows and columns together.</div>
<div class="answer"><strong>4. How does the checkbox hamburger technique work?</strong><br>
A hidden checkbox and a label (hamburger icon) are siblings of the nav links. CSS uses
<code>#menu-toggle:checked ~ .nav-links</code> to show the menu when the checkbox is checked — no JavaScript required.</div>

<h2>6. Conclusion</h2>
<p>I used Flexbox for navigation and one-dimensional alignment, CSS Grid for galleries and page areas, combined both in card layouts, and verified responsive behaviour with auto-fit columns and a checkbox hamburger menu.</p>
"""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>398 Lab 08 Report</title>
<style>
@page {{ size: A4; margin: 18mm 14mm; }}
body {{ font-family: Georgia, 'Times New Roman', serif; font-size: 11pt; line-height: 1.45; color: #111; }}
h1,h2,h3,h4 {{ font-family: Arial, Helvetica, sans-serif; color: #1e3a8a; page-break-after: avoid; }}
h1 {{ font-size: 18pt; text-align: center; margin-bottom: 0.2rem; }}
h2 {{ font-size: 14pt; border-bottom: 2px solid #1e3a8a; padding-bottom: 0.2rem; margin-top: 1.4rem; }}
h3 {{ font-size: 12pt; margin-top: 1.1rem; }}
.meta {{ text-align: center; margin-bottom: 1.5rem; }}
.meta table {{ margin: 0.75rem auto; border-collapse: collapse; }}
.meta td {{ padding: 4px 14px; border: 1px solid #ccc; }}
.cover {{ text-align: center; margin: 2rem 0 2.5rem; }}
.uni {{ font-size: 14pt; font-weight: bold; color: #1e3a8a; }}
.code {{ background: #f6f8fa; border: 1px solid #d0d7de; padding: 10px; overflow-x: auto; font: 8.5pt/1.35 ui-monospace, Menlo, Consolas, monospace; white-space: pre-wrap; word-break: break-word; }}
.shot img {{ max-width: 100%; height: auto; border: 1px solid #ccc; }}
.cap {{ font-size: 9pt; color: #444; margin: 0.25rem 0 0.8rem; }}
.task {{ page-break-inside: avoid; }}
.answer {{ margin-bottom: 0.8rem; }}
</style>
</head>
<body>
{body}
</body>
</html>"""


def main():
    capture()
    REPORTS.mkdir(parents=True, exist_ok=True)
    html_path = REPORTS / "398_Lab08.html"
    html_path.write_text(build_html(), encoding="utf-8")
    subprocess.run(
        [CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={PDF}", html_path.resolve().as_uri()],
        check=True,
        capture_output=True,
    )
    print("pdf", PDF, PDF.stat().st_size)

    ZIP.parent.mkdir(parents=True, exist_ok=True)
    if ZIP.exists():
        ZIP.unlink()
    subprocess.run(["zip", "-r", str(ZIP), "Lab08", "-x", "*.DS_Store"], cwd=str(WEB.parent), check=True, capture_output=True)
    print("zip", ZIP, ZIP.stat().st_size)

    guide = ROOT / "submissions" / "UPLOAD_THESE.txt"
    text = guide.read_text(encoding="utf-8") if guide.exists() else ""
    if "398_Lab08.pdf" not in text:
        guide.write_text(text.rstrip() + "\n\nLab 08 added:\n  398_Lab08.pdf\n  zips/398_Lab08.zip\n", encoding="utf-8")


if __name__ == "__main__":
    main()
