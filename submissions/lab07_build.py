#!/usr/bin/env python3
"""Capture Lab07 screenshots and build 398_Lab07.pdf for Abdullah Imran."""
from __future__ import annotations

import html
import http.server
import socketserver
import subprocess
import threading
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
WEB = ROOT / "labs" / "WebLab" / "Lab07"
SHOTS = ROOT / "submissions" / "screenshots" / "Lab07"
REPORTS = ROOT / "submissions" / "reports"
PDF = ROOT / "submissions" / "398_Lab07.pdf"
ZIP = ROOT / "submissions" / "zips" / "398_Lab07.zip"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
PORT = 8767
NAME, ROLL, SECTION = "Abdullah Imran", "398", "A"

PAGES = [
    ("task1_boxmodel.png", "/Task1/boxmodel.html"),
    ("task2_card.png", "/Task2/card.html"),
    ("task3_experiment.png", "/Task3/box-experiment.html"),
    ("task4_profile.png", "/Task4/profile-card.html"),
    ("task5_courses.png", "/Task5/courses.html"),
    ("task6_layout.png", "/Task6/layout.html"),
]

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


def capture():
    SHOTS.mkdir(parents=True, exist_ok=True)
    httpd = start_server()
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome")
        page = browser.new_page(viewport={"width": 1100, "height": 800})
        for name, path in PAGES:
            page.goto(f"http://127.0.0.1:{PORT}{path}", wait_until="domcontentloaded", timeout=60000)
            page.wait_for_timeout(400)
            page.evaluate(BAR)
            if "card" in name or "profile" in name:
                page.locator(".card, .profile-card").first.hover()
                page.wait_for_timeout(250)
            if "layout" in name:
                page.evaluate("window.scrollTo(0, 420)")
                page.wait_for_timeout(250)
            page.screenshot(path=str(SHOTS / name), full_page=True)
            print("shot", name)
        browser.close()
    httpd.shutdown()


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def code(title: str, path: Path) -> str:
    return f"<h4>{html.escape(title)}</h4><pre class='code'>{html.escape(read(path))}</pre>"


def img(name: str, caption: str) -> str:
    p = SHOTS / name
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
  <h1>Laboratory Manual 7</h1>
  <p>CSS Box Model, Positioning, Cards, Content Sections and Basic Page Layout</p>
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
  <h3>TASK 1: Understanding the Box Model</h3>
  {code("boxmodel.html", WEB / "Task1/boxmodel.html")}
  {img("task1_boxmodel.png", "content-box 350px vs border-box 300px (address bar visible)")}
</div>
<div class="task">
  <h3>TASK 2: Product Card with Badge and Hover Effect</h3>
  {code("card.html", WEB / "Task2/card.html")}
  {img("task2_card.png", "Product card with SALE badge and hover lift")}
</div>

<h2>4. Conceptual Student Tasks</h2>
<div class="task">
  <h3>TASK 3: Box model experiment</h3>
  {code("box-experiment.html", WEB / "Task3/box-experiment.html")}
  {img("task3_experiment.png", "Widths 350px / 300px plus margin collapsing demo")}
</div>
<div class="task">
  <h3>TASK 4: Profile card</h3>
  {code("profile-card.html", WEB / "Task4/profile-card.html")}
  {img("task4_profile.png", "Centred profile card with Online badge")}
</div>
<div class="task">
  <h3>TASK 5: Course cards section</h3>
  {code("courses.html", WEB / "Task5/courses.html")}
  {img("task5_courses.png", "Six reusable .card course cards in rows")}
</div>
<div class="task">
  <h3>TASK 6: Basic page layout</h3>
  {code("layout.html", WEB / "Task6/layout.html")}
  {img("task6_layout.png", "Sticky header, hero, 70/28 content/sidebar, fixed Back to top")}
</div>

<h2>5. Critical Thinking Questions</h2>
<div class="answer"><strong>1. Total width (content-box): width 200px, padding 15px, border 3px, margin 10px</strong><br>
Content + padding + border = 200 + 15+15 + 3+3 = <strong>236px</strong> occupied by the border box.
Including horizontal margins: 236 + 10+10 = <strong>256px</strong> of total space used in the layout.</div>
<div class="answer"><strong>2. Absolute vs fixed positioning</strong><br>
<strong>absolute</strong> is positioned relative to the nearest positioned ancestor and scrolls with the page.
<strong>fixed</strong> is positioned relative to the viewport and stays in place while scrolling.</div>
<div class="answer"><strong>3. Effect of overflow: hidden on a card with an image</strong><br>
It clips content that overflows the card’s padding box — so a full-width image is clipped to the card’s border-radius (rounded corners).</div>
<div class="answer"><strong>4. inline vs inline-block</strong><br>
<strong>inline</strong> flows in text and ignores width/height. <strong>inline-block</strong> also flows inline but accepts width, height, padding and margins like a block.</div>

<h2>6. Conclusion</h2>
<p>I compared content-box and border-box widths, built product and profile cards with absolute badges and hover lift, created a reusable course-card section, and assembled a sticky-header page layout with hero, floated columns and a fixed back-to-top button.</p>
"""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>398 Lab 07 Report</title>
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
    html_path = REPORTS / "398_Lab07.html"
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
    subprocess.run(["zip", "-r", str(ZIP), "Lab07", "-x", "*.DS_Store"], cwd=str(WEB.parent), check=True, capture_output=True)
    print("zip", ZIP, ZIP.stat().st_size)

    guide = ROOT / "submissions" / "UPLOAD_THESE.txt"
    text = guide.read_text(encoding="utf-8") if guide.exists() else ""
    if "398_Lab07.pdf" not in text:
        text = text.rstrip() + "\n\nLab 07 added:\n  398_Lab07.pdf\n  zips/398_Lab07.zip\n"
        guide.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
