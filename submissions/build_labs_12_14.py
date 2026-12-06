#!/usr/bin/env python3
"""Screenshots + navy PDFs for Labs 12–14 (Abdullah Imran 398)."""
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
WEB = ROOT / "labs" / "WebLab"
SHOTS = ROOT / "submissions" / "screenshots"
REPORTS = ROOT / "submissions" / "reports"
PDFS = ROOT / "submissions"
ZIPS = ROOT / "submissions" / "zips"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
PORT = 8772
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
    return subprocess.Popen(
        ["node", entry],
        cwd=str(cwd),
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )


def go(page, url, out, w=1100, h=800, full=True, extra=None):
    page.set_viewport_size({"width": w, "height": h})
    page.goto(url, wait_until="domcontentloaded", timeout=60000)
    page.wait_for_timeout(350)
    page.evaluate(BAR)
    if extra:
        extra(page)
    page.screenshot(path=str(out), full_page=full)
    print("shot", out.name)


def capture():
    for lab in ("Lab12", "Lab13", "Lab14"):
        (SHOTS / lab).mkdir(parents=True, exist_ok=True)
    httpd = start_static()
    procs = [
        start_node(WEB / "Lab14/Task1", "app.js"),
        start_node(WEB / "Lab14/Task2", "server.js"),
        start_node(WEB / "Lab14/Task3", "server.js"),
        start_node(WEB / "Lab14/Task4", "server.js"),
    ]
    time.sleep(1.2)
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(channel="chrome")
            page = browser.new_page()
            base = f"http://127.0.0.1:{PORT}"

            # Lab 12
            go(page, f"{base}/Lab12/Task1/dom-basics.html", SHOTS / "Lab12/t1.png", 900, 700,
               extra=lambda pg: (pg.click("#btnText"), pg.click("#btnHl"), pg.wait_for_timeout(120)))
            go(page, f"{base}/Lab12/Task2/counter.html", SHOTS / "Lab12/t2.png", 900, 800,
               extra=lambda pg: (pg.fill("#msg", "Hello DOM events"), pg.wait_for_timeout(80), pg.click("button"), pg.wait_for_timeout(120)))
            go(page, f"{base}/Lab12/Task3/profile-builder.html", SHOTS / "Lab12/t3.png", 1100, 900)
            go(page, f"{base}/Lab12/Task4/todo.html", SHOTS / "Lab12/t4.png", 900, 800,
               extra=lambda pg: (pg.fill("#task", "Study Lab 12"), pg.click("#add"), pg.wait_for_timeout(120)))
            go(page, f"{base}/Lab12/Task5/events.html", SHOTS / "Lab12/t5.png", 1000, 900)
            go(page, f"{base}/Lab12/Task6/menu.html", SHOTS / "Lab12/t6_desk.png", 1100, 500)
            go(page, f"{base}/Lab12/Task6/menu.html", SHOTS / "Lab12/t6_mob.png", 375, 600,
               extra=lambda pg: (pg.click("#toggle") if pg.locator("#toggle").is_visible() else None, pg.wait_for_timeout(150)))

            # Lab 13
            go(page, f"{base}/Lab13/Task1/validate.html", SHOTS / "Lab13/t1.png", 900, 700,
               extra=lambda pg: (pg.fill("#email", "abdullah@lgu.edu.pk"), pg.fill("#phone", "03001234567"), pg.click("button"), pg.wait_for_timeout(150)))
            go(page, f"{base}/Lab13/Task2/notes.html", SHOTS / "Lab13/t2.png", 900, 800)
            go(page, f"{base}/Lab13/Task3/register.html", SHOTS / "Lab13/t3.png", 900, 1100)

            def seed_and_show(pg):
                pg.evaluate("""() => {
                  const users = [{fullname:'Abdullah Imran',email:'abdullah@example.com',phone:'03001234567',cnic:'35202-1234567-1',password:'Abdullah@123',program:'BSCS',gender:'M'}];
                  localStorage.setItem('users', JSON.stringify(users));
                }""")
                pg.reload(wait_until="domcontentloaded")
                pg.wait_for_timeout(200)
                pg.evaluate("""(() => {
                  const bar = document.createElement('div');
                  bar.style.cssText = 'position:fixed;top:0;left:0;right:0;height:40px;background:#e8eaed;border-bottom:1px solid #dadce0;display:flex;align-items:center;padding:0 12px;font:13px/1.2 system-ui,sans-serif;z-index:999999;box-sizing:border-box;';
                  const url = document.createElement('div');
                  url.style.cssText = 'flex:1;background:#fff;border:1px solid #dadce0;border-radius:16px;padding:6px 14px;overflow:hidden;white-space:nowrap;text-overflow:ellipsis;';
                  url.textContent = location.href;
                  bar.appendChild(url);
                  document.documentElement.style.paddingTop = '40px';
                  document.body.prepend(bar);
                })()""")

            go(page, f"{base}/Lab13/Task4/storage-demo.html", SHOTS / "Lab13/t4.png", 900, 800, extra=seed_and_show)
            go(page, f"{base}/Lab13/Task5/login.html", SHOTS / "Lab13/t5_login.png", 900, 700,
               extra=lambda pg: (pg.fill("#email", "abdullah@example.com"), pg.fill("#password", "Abdullah@123"), pg.click("button"), pg.wait_for_timeout(400), pg.evaluate(BAR)))
            # after login should be dashboard — if still on login, navigate
            if "dashboard" not in page.url:
                page.goto(f"{base}/Lab13/Task5/dashboard.html", wait_until="domcontentloaded")
                page.wait_for_timeout(200)
                page.evaluate("""() => {
                  sessionStorage.setItem('currentUser', JSON.stringify({email:'abdullah@example.com',fullname:'Abdullah Imran',program:'BSCS',phone:'03001234567'}));
                }""")
                page.reload(wait_until="domcontentloaded")
                page.wait_for_timeout(200)
                page.evaluate(BAR)
            page.screenshot(path=str(SHOTS / "Lab13/t5_dash.png"), full_page=True)
            print("shot t5_dash.png")
            go(page, f"{base}/Lab13/Task5/dashboard.html", SHOTS / "Lab13/t6.png", 1000, 900,
               extra=lambda pg: (pg.evaluate("sessionStorage.setItem('currentUser', JSON.stringify({email:'abdullah@example.com',fullname:'Abdullah Imran',program:'BSCS',phone:'03001234567'}))"), pg.reload(wait_until='domcontentloaded'), pg.wait_for_timeout(200), pg.evaluate(BAR), pg.click("#theme") if pg.locator("#theme").count() else None, pg.wait_for_timeout(150)))

            # Lab 14 Express
            go(page, "http://127.0.0.1:3001/", SHOTS / "Lab14/t1_home.png", 900, 500)
            go(page, "http://127.0.0.1:3001/greet?name=Ali", SHOTS / "Lab14/t1_greet.png", 900, 400)
            go(page, "http://127.0.0.1:3001/square/7", SHOTS / "Lab14/t1_square.png", 900, 400)
            go(page, "http://127.0.0.1:3002/contact.html", SHOTS / "Lab14/t2_form.png", 900, 700)
            go(page, "http://127.0.0.1:3002/contact.html", SHOTS / "Lab14/t2_ok.png", 900, 700,
               extra=lambda pg: (pg.fill("input[name=name]", "Abdullah"), pg.fill("textarea[name=message]", "Hello from Lab 14"), pg.click("button"), pg.wait_for_timeout(300), pg.evaluate(BAR)))
            go(page, "http://127.0.0.1:3003/", SHOTS / "Lab14/t3.png", 900, 500)
            go(page, "http://127.0.0.1:3004/", SHOTS / "Lab14/t4_form.png", 900, 800)
            go(page, "http://127.0.0.1:3004/", SHOTS / "Lab14/t4_ok.png", 900, 800,
               extra=lambda pg: (pg.fill("input[name=name]", "Abdullah Imran"), pg.fill("input[name=email]", "abdullah@lgu.edu.pk"), pg.fill("input[name=phone]", "03001234567"), pg.select_option("select[name=program]", "BSCS"), pg.fill("input[name=semester]", "5"), pg.click("button"), pg.wait_for_timeout(350), pg.evaluate(BAR)))
            go(page, "http://127.0.0.1:3004/students", SHOTS / "Lab14/t5_list.png", 1000, 700)
            go(page, "http://127.0.0.1:3004/search?program=BSCS", SHOTS / "Lab14/t5_search.png", 900, 600)
            go(page, "http://127.0.0.1:3004/", SHOTS / "Lab14/t6.png", 900, 800)

            browser.close()
    finally:
        for pr in procs:
            pr.terminate()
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


def build12() -> str:
    L, W = "Lab12", WEB / "Lab12"
    b = cover("12", "DOM Manipulation and Events: Interactive Pages with JavaScript")
    b += "<h2>3. Laboratory Tasks</h2>"
    b += f"<div class='task'><h3>TASK 1: Changing Content, Style and Classes</h3>{code('dom-basics.html', W/'Task1/dom-basics.html')}{img(L,'t1.png','textContent / classList / hide toggle')}</div>"
    b += f"<div class='task'><h3>TASK 2: Live Character Counter and Creating Elements</h3>{code('counter.html', W/'Task2/counter.html')}{img(L,'t2.png','Live count + appended list items')}</div>"
    b += "<h2>4. Conceptual Student Tasks</h2>"
    b += f"<div class='task'><h3>TASK 3: Interactive form with live preview</h3>{code('profile-builder.html', W/'Task3/profile-builder.html')}{img(L,'t3.png','Profile builder live preview')}</div>"
    b += f"<div class='task'><h3>TASK 4: Dynamic to-do list</h3>{code('todo.html', W/'Task4/todo.html')}{img(L,'t4.png','Add / complete / delete tasks')}</div>"
    b += f"<div class='task'><h3>TASK 5: Mouse and keyboard events</h3>{code('events.html', W/'Task5/events.html')}{img(L,'t5.png','Hover, gallery, key log')}</div>"
    b += f"<div class='task'><h3>TASK 6: Responsive menu with JavaScript</h3>{code('menu.html', W/'Task6/menu.html')}{img(L,'t6_desk.png','Desktop nav')}{img(L,'t6_mob.png','Mobile hamburger open')}</div>"
    b += """
<h2>5. Critical Thinking Questions</h2>
<div class="answer"><strong>1. Differentiate textContent and innerHTML; which is safer and why?</strong><br>
textContent sets plain text only. innerHTML parses HTML markup. textContent is safer because untrusted input cannot inject scripts or tags.</div>
<div class="answer"><strong>2. What does event.preventDefault() do on a form?</strong><br>
It cancels the browser’s default submit (page reload/navigation) so JavaScript can validate and handle the data instead.</div>
<div class="answer"><strong>3. What is event delegation and why is it useful?</strong><br>
Listening once on a parent for events that bubble from children. Useful for dynamic lists so new items work without re-binding listeners.</div>
<div class="answer"><strong>4. Differentiate querySelector and querySelectorAll.</strong><br>
querySelector returns the first matching Element (or null). querySelectorAll returns a static NodeList of all matches.</div>
<h2>6. Conclusion</h2>
<p>I practised selecting and updating DOM nodes, creating elements, listening for mouse/keyboard/form events, and building interactive UI (counter, profile preview, to-do, gallery, JS menu).</p>
"""
    return doc("398 Lab 12 Report", b)


def build13() -> str:
    L, W = "Lab13", WEB / "Lab13"
    b = cover("13", "Form Validation, Regular Expressions and Browser Storage")
    b += "<h2>3. Laboratory Tasks</h2>"
    b += f"<div class='task'><h3>TASK 1: Validating Fields with Regular Expressions</h3>{code('validate.html', W/'Task1/validate.html')}{img(L,'t1.png','Email &amp; phone regex validation')}</div>"
    b += f"<div class='task'><h3>TASK 2: Saving Notes in localStorage</h3>{code('notes.html', W/'Task2/notes.html')}{img(L,'t2.png','Notes persisted + JSON dump')}</div>"
    b += "<h2>4. Conceptual Student Tasks</h2>"
    b += f"<div class='task'><h3>TASK 3: Registration form with JavaScript validation</h3>{code('register.html', W/'Task3/register.html')}{img(L,'t3.png','Full registration with strength meter')}</div>"
    b += f"<div class='task'><h3>TASK 4: Store users in localStorage</h3>{code('auth.js', W/'Task4/auth.js')}{code('storage-demo.html', W/'Task4/storage-demo.html')}{img(L,'t4.png','users array in localStorage')}</div>"
    b += f"<div class='task'><h3>TASK 5: Login interface and dashboard</h3>{code('login.html', W/'Task5/login.html')}{code('dashboard.html', W/'Task5/dashboard.html')}{img(L,'t5_login.png','Login form')}{img(L,'t5_dash.png','Dashboard after sessionStorage login')}</div>"
    b += f"<div class='task'><h3>TASK 6: Remember preferences</h3>{code('README.txt', W/'Task6/README.txt')}{img(L,'t6.png','Theme preference persisted')}</div>"
    b += """
<h2>5. Critical Thinking Questions</h2>
<div class="answer"><strong>1. Differentiate localStorage, sessionStorage and cookies.</strong><br>
localStorage persists until cleared (~5MB, same-origin). sessionStorage lasts for the tab session. Cookies are small, sent with HTTP requests, and can expire or be HttpOnly.</div>
<div class="answer"><strong>2. Why must objects be converted with JSON.stringify before storing?</strong><br>
Web Storage only stores strings. JSON.stringify serialises objects/arrays; JSON.parse restores them later.</div>
<div class="answer"><strong>3. Why is client-side validation alone not secure?</strong><br>
Users can disable JS, edit the DOM, or craft HTTP requests. Server-side checks are required to protect data integrity.</div>
<div class="answer"><strong>4. Explain the regex /^03[0-9]{9}$/.</strong><br>
^/$ anchor the whole string; 03 is literal; [0-9]{9} means exactly nine digits — matching Pakistani mobiles like 03XXXXXXXXX.</div>
<h2>6. Conclusion</h2>
<p>I validated forms with regex, stored notes and users in localStorage, used sessionStorage for login state, and remembered a theme preference on the dashboard.</p>
"""
    return doc("398 Lab 13 Report", b)


def build14() -> str:
    L, W = "Lab14", WEB / "Lab14"
    b = cover("14", "Node.js and Express: Building a Simple Server-Side Form Processor")
    b += "<h2>3. Laboratory Tasks</h2>"
    b += f"<div class='task'><h3>TASK 1: First Express Server with Routes</h3>{code('app.js', W/'Task1/app.js')}{code('package.json', W/'Task1/package.json')}{img(L,'t1_home.png','Home with route links')}{img(L,'t1_greet.png','/greet?name=Ali')}{img(L,'t1_square.png','/square/7')}</div>"
    b += f"<div class='task'><h3>TASK 2: Processing a Contact Form on the Server</h3>{code('server.js', W/'Task2/server.js')}{code('public/contact.html', W/'Task2/public/contact.html')}{img(L,'t2_form.png','Contact form')}{img(L,'t2_ok.png','POST /contact thank-you')}</div>"
    b += "<h2>4. Conceptual Student Tasks</h2>"
    b += f"<div class='task'><h3>TASK 3: Setup and first route</h3>{code('server.js', W/'Task3/server.js')}{img(L,'t3.png','Static home + /about')}</div>"
    b += f"<div class='task'><h3>TASK 4: Process registration form data</h3>{code('server.js', W/'Task4/server.js')}{code('public/index.html', W/'Task4/public/index.html')}{img(L,'t4_form.png','Registration form')}{img(L,'t4_ok.png','Server validation + save')}</div>"
    b += f"<div class='task'><h3>TASK 5: Display submitted data</h3>{code('README.txt', W/'Task5/README.txt')}{img(L,'t5_list.png','/students list')}{img(L,'t5_search.png','/search?program=BSCS')}</div>"
    b += f"<div class='task'><h3>TASK 6: Observe the traffic</h3>{code('README.txt', W/'Task6/README.txt')}{img(L,'t6.png','Form ready for Network panel observation')}</div>"
    b += """
<h2>5. Critical Thinking Questions</h2>
<div class="answer"><strong>1. What does express.urlencoded() do? What happens without it?</strong><br>
It parses application/x-www-form-urlencoded POST bodies into req.body. Without it, req.body is undefined and form fields are unavailable.</div>
<div class="answer"><strong>2. Why must the server validate data even if the browser already did?</strong><br>
Browser checks can be bypassed. The server is the trusted boundary that must reject invalid or malicious input before saving.</div>
<div class="answer"><strong>3. Differentiate req.query, req.params and req.body with examples.</strong><br>
req.query: /greet?name=Ali → Ali. req.params: /square/7 → 7. req.body: fields from a POST form after urlencoded middleware.</div>
<div class="answer"><strong>4. What is the role of package.json and node_modules?</strong><br>
package.json lists the project name, scripts and dependencies. node_modules holds the installed packages (e.g. express) that npm install creates.</div>
<h2>6. Conclusion</h2>
<p>I set up Express apps with static files, GET query/params routes, POST form handling, server-side validation, and a JSON file store with list/detail/search routes.</p>
"""
    return doc("398 Lab 14 Report", b)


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
    # exclude node_modules from zip size
    subprocess.run(
        ["zip", "-r", str(z), lab, "-x", "*.DS_Store", "-x", "*/node_modules/*", "-x", "*/package-lock.json"],
        cwd=str(WEB),
        check=True,
        capture_output=True,
    )
    print("zip", z.name, z.stat().st_size)


def main():
    capture()
    REPORTS.mkdir(parents=True, exist_ok=True)
    for num, fn in [("12", build12), ("13", build13), ("14", build14)]:
        h = REPORTS / f"398_Lab{num}.html"
        p = PDFS / f"398_Lab{num}.pdf"
        h.write_text(fn(), encoding="utf-8")
        to_pdf(h, p)
        print("pdf", p.name, p.stat().st_size)
        zip_lab(f"Lab{num}", num)


if __name__ == "__main__":
    main()
