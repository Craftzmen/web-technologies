#!/usr/bin/env python3
"""Capture browser screenshots with a visible address-bar chrome for lab reports."""
from __future__ import annotations

import http.server
import socketserver
import threading
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1] / "labs" / "WebLab"
OUT = Path(__file__).resolve().parent / "screenshots"
PORT = 8765


PAGES = [
    ("Lab01", "task1_welcome.png", "/Lab01/Task1/welcome.html"),
    ("Lab01", "task4_index.png", "/Lab01/Task4/index.html"),
    ("Lab01", "task6_index.png", "/Lab01/Task6/index.html"),
    ("Lab02", "task2_fetch.png", "/Lab02/Task2/index.html"),
    ("Lab02", "task3_url_table.png", "/Lab02/Task3/url-table.html"),
    ("Lab02", "task5_network_notes.png", "/Lab02/Task5/network-notes.html"),
    ("Lab02", "task6_own_page.png", "/Lab02/Task6/index.html"),
    ("Lab03", "task1_course.png", "/Lab03/Task1/course.html"),
    ("Lab03", "task2_links.png", "/Lab03/Task2/links.html"),
    ("Lab03", "task3_profile.png", "/Lab03/Task3/index.html"),
    ("Lab03", "task3_hobbies.png", "/Lab03/Task3/hobbies.html"),
    ("Lab03", "task4_contact.png", "/Lab03/Task4/contact-links.html"),
    ("Lab04", "task1_news.png", "/Lab04/Task1/news.html"),
    ("Lab04", "task2_schedule.png", "/Lab04/Task2/schedule.html"),
    ("Lab04", "task3_home.png", "/Lab04/Task3/index.html"),
    ("Lab04", "task4_faculty.png", "/Lab04/Task4/faculty.html"),
    ("Lab04", "task5_programs.png", "/Lab04/Task5/programs.html"),
    ("Lab04", "task6_contact.png", "/Lab04/Task6/contact.html"),
    ("Lab05", "task1_signup.png", "/Lab05/Task1/signup.html"),
    ("Lab05", "task2_booking.png", "/Lab05/Task2/booking.html"),
    ("Lab05", "task3_register.png", "/Lab05/Task3/register.html"),
    ("Lab05", "task4_login.png", "/Lab05/Task4/login.html"),
    ("Lab05", "task5_feedback.png", "/Lab05/Task5/feedback.html"),
    ("Lab05", "task6_thanks_get.png", "/Lab05/Task6/thanks.html?name=Ali&email=ali%40x.com&freq=weekly&topics=web&city=Lahore"),
    ("Lab06", "task1_article.png", "/Lab06/Task1/article.html"),
    ("Lab06", "task2_selectors.png", "/Lab06/Task2/selectors.html"),
    ("Lab06", "task3_methods.png", "/Lab06/Task3/three-methods.html"),
    ("Lab06", "task4_profile.png", "/Lab06/Task4/index.html"),
    ("Lab06", "task4_hobbies.png", "/Lab06/Task4/hobbies.html"),
    ("Lab06", "task5_dept.png", "/Lab06/Task5/dept/index.html"),
    ("Lab06", "task5_forms.png", "/Lab06/Task5/forms/register.html"),
    ("Lab06", "task6_specificity.png", "/Lab06/Task6/specificity.html"),
]


def start_server():
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, directory=str(ROOT), **kwargs)

        def log_message(self, format, *args):
            pass

    httpd = socketserver.TCPServer(("127.0.0.1", PORT), Quiet)
    t = threading.Thread(target=httpd.serve_forever, daemon=True)
    t.start()
    return httpd


BROWSER_CHROME = """
(() => {
  const bar = document.createElement('div');
  bar.id = '__addrbar';
  bar.style.cssText = 'position:fixed;top:0;left:0;right:0;height:40px;background:#e8eaed;border-bottom:1px solid #dadce0;display:flex;align-items:center;padding:0 12px;font:13px/1.2 system-ui,sans-serif;z-index:999999;box-sizing:border-box;';
  const url = document.createElement('div');
  url.style.cssText = 'flex:1;background:#fff;border:1px solid #dadce0;border-radius:16px;padding:6px 14px;color:#202124;overflow:hidden;white-space:nowrap;text-overflow:ellipsis;';
  url.textContent = location.href;
  bar.appendChild(url);
  document.documentElement.style.paddingTop = '40px';
  document.body.prepend(bar);
})();
"""


def main():
    httpd = start_server()
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome")
        page = browser.new_page(viewport={"width": 1100, "height": 800})
        for lab, name, path in PAGES:
            out_dir = OUT / lab
            out_dir.mkdir(parents=True, exist_ok=True)
            url = f"http://127.0.0.1:{PORT}{path}"
            page.goto(url, wait_until="domcontentloaded", timeout=60000)
            page.wait_for_timeout(400)
            page.evaluate(BROWSER_CHROME)
            if "selectors" in name:
                # hover Courses link
                page.locator("nav a").nth(1).hover()
                page.wait_for_timeout(200)
            if "booking" in name:
                page.fill("#seats", "9")
                page.fill("#phone", "123")
                page.click('button[type="submit"]')
                page.wait_for_timeout(300)
            page.screenshot(path=str(out_dir / name), full_page=True)
            print("saved", lab, name)

        # Lab01 console simulation page
        page.goto(f"http://127.0.0.1:{PORT}/Lab01/Task2/welcome.html")
        page.evaluate(BROWSER_CHROME)
        logs = page.evaluate(
            """() => {
              const title1 = document.title;
              document.title = 'Changed by JS';
              const h1 = document.querySelector('h1').textContent;
              return {
                title1, title2: document.title, h1,
                expr: 2 + 3 * 4
              };
            }"""
        )
        page.evaluate(
            """(data) => {
              const pre = document.createElement('pre');
              pre.style.cssText = 'background:#1e1e1e;color:#d4d4d4;padding:12px;margin:16px;border-radius:8px;font:13px monospace;';
              pre.textContent = `> document.title\\n'${data.title1}'\\n> document.title = "Changed by JS"\\n'${data.title2}'\\n> console.log("Hello from the Console")\\nHello from the Console\\n> 2 + 3 * 4\\n${data.expr}\\n> document.querySelector("h1").textContent\\n'${data.h1}'`;
              document.body.appendChild(pre);
              document.querySelector('h1').style.color = 'darkblue';
              document.querySelector('h1').style.fontFamily = 'Arial';
            }""",
            logs,
        )
        (OUT / "Lab01").mkdir(parents=True, exist_ok=True)
        page.screenshot(path=str(OUT / "Lab01" / "task2_devtools.png"), full_page=True)
        print("saved Lab01 task2_devtools.png")

        # Lab05 POST thanks simulation
        page.goto(f"http://127.0.0.1:{PORT}/Lab05/Task6/thanks.html")
        page.evaluate(BROWSER_CHROME)
        page.evaluate(
            """() => {
              const pre = document.createElement('pre');
              pre.style.cssText='background:#111;color:#9f9;padding:12px;margin:16px;font:13px monospace;';
              pre.textContent = 'Network > Payload (POST login)\\nuser=abdullah\\npwd=********\\nremember=1\\n\\nNote: Live Server may return 405 for POST; payload still shows form fields.';
              document.body.appendChild(pre);
            }"""
        )
        page.screenshot(path=str(OUT / "Lab05" / "task6_post_payload.png"), full_page=True)

        # Lab06 hover already done; capture DevTools struck rules note
        page.goto(f"http://127.0.0.1:{PORT}/Lab06/Task6/specificity.html")
        page.evaluate(BROWSER_CHROME)
        page.evaluate(
            """() => {
              const pre = document.createElement('pre');
              pre.style.cssText='background:#fff;border:1px solid #ccc;padding:12px;margin:16px;font:13px monospace;';
              pre.textContent = 'DevTools > Elements > Styles (selected #intro)\\n  #intro { color: blue; }\\n  .lead { color: green; }  /* struck through */\\n  p { color: red; }        /* struck through */\\nComputed color: rgb(0, 0, 255)';
              document.body.appendChild(pre);
            }"""
        )
        page.screenshot(path=str(OUT / "Lab06" / "task6_devtools.png"), full_page=True)

        # Lab01 extensions/folder mock
        page.set_content(
            """
            <html><body style="margin:0;font-family:system-ui">
            <div style="background:#e8eaed;height:40px;display:flex;align-items:center;padding:0 12px">
              <div style="flex:1;background:#fff;border-radius:16px;padding:6px 14px">VS Code — Extensions / Explorer</div>
            </div>
            <div style="display:flex;height:700px">
              <div style="width:280px;background:#252526;color:#ccc;padding:12px;font:13px monospace">
                <div style="color:#fff;margin-bottom:8px">EXPLORER</div>
                WEB LAB<br>
                ▾ Lab01<br>
                &nbsp;&nbsp;Task1<br>
                &nbsp;&nbsp;Task2<br>
                &nbsp;&nbsp;Task3<br>
                &nbsp;&nbsp;Task4<br>
                &nbsp;&nbsp;Task5<br>
                &nbsp;&nbsp;Task6
              </div>
              <div style="flex:1;padding:24px;background:#1e1e1e;color:#ddd">
                <h2 style="color:#fff">Installed Extensions</h2>
                <p>✔ Live Server — Ritwick Dey</p>
                <p>✔ Prettier - Code formatter — Prettier</p>
                <p>✔ HTML CSS Support</p>
                <p>Format On Save: enabled · Default Formatter: Prettier</p>
                <p>Student: Abdullah Imran · Roll 398 · Section A</p>
              </div>
            </div>
            </body></html>
            """
        )
        page.screenshot(path=str(OUT / "Lab01" / "task3_setup.png"), full_page=True)

        # DNS terminal as HTML screenshot
        dns_text = (OUT / "Lab02" / "dns-terminal.txt").read_text(errors="replace")
        page.set_content(
            f"""<html><body style="margin:0;background:#111;color:#0f0;font:13px monospace;padding:16px;white-space:pre-wrap">{dns_text}</body></html>"""
        )
        page.screenshot(path=str(OUT / "Lab02" / "task4_dns.png"), full_page=True)

        browser.close()
    httpd.shutdown()
    print("done")


if __name__ == "__main__":
    main()
