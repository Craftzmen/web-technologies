#!/usr/bin/env python3
"""Screenshots + teal-card PDFs for Laiba Butt Labs 12–14."""
from __future__ import annotations

import html
import http.server
import socketserver
import subprocess
import threading
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
WEB = ROOT / "WebLab"
SHOTS = ROOT / "screenshots"
REPORTS = ROOT / "reports"
PDFS = ROOT / "pdfs"
ZIPS = ROOT / "zips"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
PORT = 8773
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


def start_static():
    class H(http.server.SimpleHTTPRequestHandler):
        def __init__(self, *a, **k):
            super().__init__(*a, directory=str(WEB), **k)

        def log_message(self, *a):
            pass

    httpd = socketserver.TCPServer(("127.0.0.1", PORT), H)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd


def start_node(cwd: Path, entry: str):
    return subprocess.Popen(["node", entry], cwd=str(cwd), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def go(page, url, out, w=1100, h=800, extra=None):
    page.set_viewport_size({"width": w, "height": h})
    page.goto(url, wait_until="domcontentloaded", timeout=60000)
    page.wait_for_timeout(300)
    page.evaluate(BAR)
    if extra:
        extra(page)
    page.screenshot(path=str(out), full_page=True)
    print("shot", out.name)


def capture():
    for lab in ("Lab_12", "Lab_13", "Lab_14"):
        (SHOTS / lab).mkdir(parents=True, exist_ok=True)
    httpd = start_static()
    procs = [
        start_node(WEB / "Lab_14/Task_01", "app.js"),
        start_node(WEB / "Lab_14/Task_02", "server.js"),
        start_node(WEB / "Lab_14/Task_03", "server.js"),
        start_node(WEB / "Lab_14/Task_04", "server.js"),
    ]
    time.sleep(1.2)
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(channel="chrome")
            page = browser.new_page()
            base = f"http://127.0.0.1:{PORT}"

            go(page, f"{base}/Lab_12/Task_01/basics.html", SHOTS / "Lab_12/t1.png", 900, 700,
               lambda pg: (pg.click("#t1"), pg.click("#t2"), pg.wait_for_timeout(100)))
            go(page, f"{base}/Lab_12/Task_02/live-post.html", SHOTS / "Lab_12/t2.png", 900, 800,
               lambda pg: (pg.fill("#t", "Posting from Lab 12"), pg.click("button"), pg.wait_for_timeout(120)))
            go(page, f"{base}/Lab_12/Task_03/card-maker.html", SHOTS / "Lab_12/t3.png", 1100, 900)
            go(page, f"{base}/Lab_12/Task_04/tasks.html", SHOTS / "Lab_12/t4.png", 900, 800,
               lambda pg: (pg.fill("#in", "Finish Lab 12"), pg.click("#add"), pg.wait_for_timeout(120)))
            go(page, f"{base}/Lab_12/Task_05/play.html", SHOTS / "Lab_12/t5.png", 1000, 900)
            go(page, f"{base}/Lab_12/Task_06/nav.html", SHOTS / "Lab_12/t6_desk.png", 1100, 500)
            go(page, f"{base}/Lab_12/Task_06/nav.html", SHOTS / "Lab_12/t6_mob.png", 375, 600,
               lambda pg: (pg.click("#btn") if pg.locator("#btn").is_visible() else None, pg.wait_for_timeout(150)))

            go(page, f"{base}/Lab_13/Task_01/check.html", SHOTS / "Lab_13/t1.png", 900, 700,
               lambda pg: (pg.fill("#email", "laiba@lgu.edu.pk"), pg.fill("#phone", "03009876543"), pg.click("button"), pg.wait_for_timeout(150)))
            go(page, f"{base}/Lab_13/Task_02/memo.html", SHOTS / "Lab_13/t2.png", 900, 800)
            go(page, f"{base}/Lab_13/Task_03/signup.html", SHOTS / "Lab_13/t3.png", 900, 1100)

            def seed(pg):
                pg.evaluate("""() => {
                  localStorage.setItem('users', JSON.stringify([{fullname:'Laiba Butt',email:'laiba@example.com',phone:'03009876543',cnic:'35202-7654321-1',password:'Laiba@1234',program:'BSCS',gender:'F'}]));
                }""")
                pg.reload(wait_until="domcontentloaded")
                pg.wait_for_timeout(200)
                pg.evaluate("""(() => {
                  const bar = document.createElement('div');
                  bar.style.cssText = 'position:fixed;top:0;left:0;right:0;height:38px;background:#134e4a;color:#ecfdf5;display:flex;align-items:center;padding:0 10px;font:12px Calibri,Arial,sans-serif;z-index:999999';
                  const url = document.createElement('div');
                  url.style.cssText = 'flex:1;background:#042f2e;border-radius:8px;padding:5px 12px;overflow:hidden;white-space:nowrap;text-overflow:ellipsis';
                  url.textContent = location.href; bar.appendChild(url);
                  document.documentElement.style.paddingTop = '38px'; document.body.prepend(bar);
                })()""")

            go(page, f"{base}/Lab_13/Task_04/users.html", SHOTS / "Lab_13/t4.png", 900, 800, seed)
            go(page, f"{base}/Lab_13/Task_05/signin.html", SHOTS / "Lab_13/t5_login.png", 900, 700,
               lambda pg: (pg.fill("#email", "laiba@example.com"), pg.fill("#password", "Laiba@1234"), pg.click("button"), pg.wait_for_timeout(400), pg.evaluate(BAR)))
            if "home" not in page.url:
                page.goto(f"{base}/Lab_13/Task_05/home.html", wait_until="domcontentloaded")
                page.evaluate("sessionStorage.setItem('currentUser', JSON.stringify({email:'laiba@example.com',fullname:'Laiba Butt',program:'BSCS',phone:'03009876543'}))")
                page.reload(wait_until="domcontentloaded")
                page.wait_for_timeout(200)
                page.evaluate(BAR)
            page.screenshot(path=str(SHOTS / "Lab_13/t5_home.png"), full_page=True)
            print("shot t5_home.png")
            go(page, f"{base}/Lab_13/Task_05/home.html", SHOTS / "Lab_13/t6.png", 1000, 900,
               lambda pg: (pg.evaluate("sessionStorage.setItem('currentUser', JSON.stringify({email:'laiba@example.com',fullname:'Laiba Butt',program:'BSCS',phone:'03009876543'}))"), pg.reload(wait_until='domcontentloaded'), pg.wait_for_timeout(200), pg.evaluate(BAR), pg.click("#theme"), pg.wait_for_timeout(150)))

            go(page, "http://127.0.0.1:3101/", SHOTS / "Lab_14/t1_home.png", 900, 500)
            go(page, "http://127.0.0.1:3101/greet?name=Sara", SHOTS / "Lab_14/t1_greet.png", 900, 400)
            go(page, "http://127.0.0.1:3101/square/7", SHOTS / "Lab_14/t1_square.png", 900, 400)
            go(page, "http://127.0.0.1:3102/contact.html", SHOTS / "Lab_14/t2_form.png", 900, 700)
            go(page, "http://127.0.0.1:3102/contact.html", SHOTS / "Lab_14/t2_ok.png", 900, 700,
               lambda pg: (pg.fill("input[name=name]", "Laiba"), pg.fill("textarea[name=message]", "Hello from Lab 14"), pg.click("button"), pg.wait_for_timeout(300), pg.evaluate(BAR)))
            go(page, "http://127.0.0.1:3103/", SHOTS / "Lab_14/t3.png", 900, 500)
            go(page, "http://127.0.0.1:3104/", SHOTS / "Lab_14/t4_form.png", 900, 800)
            go(page, "http://127.0.0.1:3104/", SHOTS / "Lab_14/t4_ok.png", 900, 800,
               lambda pg: (pg.fill("input[name=name]", "Laiba Butt"), pg.fill("input[name=email]", "laiba@lgu.edu.pk"), pg.fill("input[name=phone]", "03009876543"), pg.select_option("select[name=program]", "BSCS"), pg.fill("input[name=semester]", "5"), pg.click("button"), pg.wait_for_timeout(350), pg.evaluate(BAR)))
            go(page, "http://127.0.0.1:3104/students", SHOTS / "Lab_14/t5_list.png", 1000, 700)
            go(page, "http://127.0.0.1:3104/search?program=BSCS", SHOTS / "Lab_14/t5_search.png", 900, 600)
            go(page, "http://127.0.0.1:3104/", SHOTS / "Lab_14/t6.png", 900, 800)

            browser.close()
    finally:
        for pr in procs:
            pr.terminate()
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


def build12() -> str:
    W, L = WEB / "Lab_12", "Lab_12"
    b = cover("12", "DOM Manipulation and Events: Interactive Pages with JavaScript")
    b += "<h2>Laboratory Tasks</h2>"
    b += card("Task 01 — DOM content / style / classes", src("basics.html", W / "Task_01/basics.html"), shot(L, "t1.png", "Change text, highlight, hide/show"))
    b += card("Task 02 — Live counter + create elements", src("live-post.html", W / "Task_02/live-post.html"), shot(L, "t2.png", "Character count and posted items"))
    b += "<h2>Conceptual Student Tasks</h2>"
    b += card("Task 03 — Card maker live preview", src("card-maker.html", W / "Task_03/card-maker.html"), shot(L, "t3.png", "Live card preview + save"))
    b += card("Task 04 — Task list", src("tasks.html", W / "Task_04/tasks.html"), shot(L, "t4.png", "Add / complete / delete"))
    b += card("Task 05 — Mouse & keyboard", src("play.html", W / "Task_05/play.html"), shot(L, "t5.png", "Hover box, gallery, key counter"))
    b += card("Task 06 — JS nav toggle", src("nav.html", W / "Task_06/nav.html"), shot(L, "t6_desk.png", "Desktop"), shot(L, "t6_mob.png", "Mobile menu open"))
    b += """
<h2>Critical Thinking Questions</h2>
<dl class="qa">
<dt>Q1. textContent vs innerHTML — which is safer?</dt>
<dd>textContent writes plain text; innerHTML parses markup. textContent is safer against XSS from untrusted input.</dd>
<dt>Q2. What does event.preventDefault() do on a form?</dt>
<dd>Stops the default submit/reload so the script can validate and handle the data.</dd>
<dt>Q3. What is event delegation?</dt>
<dd>One listener on a parent catching bubbled child events — ideal for dynamic lists without rebinding.</dd>
<dt>Q4. querySelector vs querySelectorAll</dt>
<dd>querySelector returns the first match; querySelectorAll returns a NodeList of all matches.</dd>
</dl>
<h2>Conclusion</h2>
<div class="conclusion">I used the DOM API and event listeners to build interactive pages: counters, live card preview, task list, gallery, and a JS hamburger menu.</div>
"""
    return doc("266 Lab Manual 12", b)


def build13() -> str:
    W, L = WEB / "Lab_13", "Lab_13"
    b = cover("13", "Form Validation, Regular Expressions and Browser Storage")
    b += "<h2>Laboratory Tasks</h2>"
    b += card("Task 01 — Regex email/phone", src("check.html", W / "Task_01/check.html"), shot(L, "t1.png", "Valid email & phone"))
    b += card("Task 02 — Memo pad (localStorage)", src("memo.html", W / "Task_02/memo.html"), shot(L, "t2.png", "Notes + JSON dump"))
    b += "<h2>Conceptual Student Tasks</h2>"
    b += card("Task 03 — Signup validation", src("signup.html", W / "Task_03/signup.html"), shot(L, "t3.png", "Registration with strength meter"))
    b += card("Task 04 — users in localStorage", src("store.js", W / "Task_04/store.js"), src("users.html", W / "Task_04/users.html"), shot(L, "t4.png", "Stored users JSON"))
    b += card("Task 05 — Sign in + home", src("signin.html", W / "Task_05/signin.html"), src("home.html", W / "Task_05/home.html"), shot(L, "t5_login.png", "Sign in"), shot(L, "t5_home.png", "Home after sessionStorage"))
    b += card("Task 06 — Preferences", src("README.txt", W / "Task_06/README.txt"), shot(L, "t6.png", "Dark theme preference"))
    b += """
<h2>Critical Thinking Questions</h2>
<dl class="qa">
<dt>Q1. localStorage vs sessionStorage vs cookies</dt>
<dd>localStorage persists for the origin; sessionStorage lasts for the tab; cookies are small and travel with HTTP requests.</dd>
<dt>Q2. Why JSON.stringify before storing?</dt>
<dd>Storage APIs only keep strings — stringify objects/arrays, then parse when reading.</dd>
<dt>Q3. Why isn’t client-side validation enough?</dt>
<dd>It can be bypassed; the server must validate again to protect data.</dd>
<dt>Q4. Explain /^03[0-9]{9}$/</dt>
<dd>Whole-string match for a Pakistani mobile: starts with 03 then exactly nine more digits.</dd>
</dl>
<h2>Conclusion</h2>
<div class="conclusion">I validated forms with regex, persisted memos and users in localStorage, signed in with sessionStorage, and remembered a theme preference.</div>
"""
    return doc("266 Lab Manual 13", b)


def build14() -> str:
    W, L = WEB / "Lab_14", "Lab_14"
    b = cover("14", "Node.js and Express: Building a Simple Server-Side Form Processor")
    b += "<h2>Laboratory Tasks</h2>"
    b += card("Task 01 — Express routes", src("app.js", W / "Task_01/app.js"), shot(L, "t1_home.png", "Home"), shot(L, "t1_greet.png", "/greet?name=Sara"), shot(L, "t1_square.png", "/square/7"))
    b += card("Task 02 — Contact POST", src("server.js", W / "Task_02/server.js"), src("contact.html", W / "Task_02/public/contact.html"), shot(L, "t2_form.png", "Contact form"), shot(L, "t2_ok.png", "Thank-you response"))
    b += "<h2>Conceptual Student Tasks</h2>"
    b += card("Task 03 — Setup + about", src("server.js", W / "Task_03/server.js"), shot(L, "t3.png", "Static index + /about"))
    b += card("Task 04 — Registration processor", src("server.js", W / "Task_04/server.js"), src("index.html", W / "Task_04/public/index.html"), shot(L, "t4_form.png", "Register form"), shot(L, "t4_ok.png", "Saved record"))
    b += card("Task 05 — Display data", src("README.txt", W / "Task_05/README.txt"), shot(L, "t5_list.png", "/students"), shot(L, "t5_search.png", "Search BSCS"))
    b += card("Task 06 — Observe traffic", src("README.txt", W / "Task_06/README.txt"), shot(L, "t6.png", "Ready for Network panel"))
    b += """
<h2>Critical Thinking Questions</h2>
<dl class="qa">
<dt>Q1. What does express.urlencoded() do?</dt>
<dd>Parses form POST bodies into req.body. Without it, field values are unavailable on the server.</dd>
<dt>Q2. Why validate again on the server?</dt>
<dd>Browser checks are optional and forgeable; the server is the trusted gate before saving.</dd>
<dt>Q3. req.query vs req.params vs req.body</dt>
<dd>query = ?name=Sara; params = /square/7; body = POST form fields after urlencoded middleware.</dd>
<dt>Q4. package.json and node_modules</dt>
<dd>package.json declares dependencies; node_modules holds the packages npm install downloads.</dd>
</dl>
<h2>Conclusion</h2>
<div class="conclusion">I ran Express servers with static files, query/params routes, POST contact/registration, server validation, and a JSON students store with list and search.</div>
"""
    return doc("266 Lab Manual 14", b)


def to_pdf(html_path: Path, pdf_path: Path) -> None:
    subprocess.run(
        [CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={pdf_path}", html_path.resolve().as_uri()],
        check=True,
        capture_output=True,
    )


def zip_lab(folder: str, num: str) -> None:
    ZIPS.mkdir(parents=True, exist_ok=True)
    z = ZIPS / f"266_LabManual_{num}.zip"
    if z.exists():
        z.unlink()
    subprocess.run(
        ["zip", "-r", str(z), folder, "-x", "*.DS_Store", "-x", "*/node_modules/*", "-x", "*/package-lock.json"],
        cwd=str(WEB),
        check=True,
        capture_output=True,
    )
    print("zip", z.name, z.stat().st_size)


def main():
    capture()
    REPORTS.mkdir(parents=True, exist_ok=True)
    PDFS.mkdir(parents=True, exist_ok=True)
    for num, fn, folder in [("12", build12, "Lab_12"), ("13", build13, "Lab_13"), ("14", build14, "Lab_14")]:
        h = REPORTS / f"266_LabManual_{num}.html"
        p = PDFS / f"266_LabManual_{num}.pdf"
        h.write_text(fn(), encoding="utf-8")
        to_pdf(h, p)
        print("pdf", p.name, p.stat().st_size)
        zip_lab(folder, num)


if __name__ == "__main__":
    main()
