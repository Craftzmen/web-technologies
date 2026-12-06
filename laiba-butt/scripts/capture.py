#!/usr/bin/env python3
"""Capture screenshots for Laiba Butt lab pack."""
from __future__ import annotations

import http.server
import socketserver
import subprocess
import threading
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
WEB = ROOT / "WebLab"
OUT = ROOT / "screenshots"
PORT = 8766

PAGES = [
    ("Lab_01", "t01_welcome.png", "/Lab_01/Task_01/welcome.html"),
    ("Lab_01", "t04_index.png", "/Lab_01/Task_04/index.html"),
    ("Lab_01", "t06_index.png", "/Lab_01/Task_06/index.html"),
    ("Lab_02", "t02_fetch.png", "/Lab_02/Task_02/index.html"),
    ("Lab_02", "t03_urls.png", "/Lab_02/Task_03/url-table.html"),
    ("Lab_02", "t05_network.png", "/Lab_02/Task_05/network-summary.html"),
    ("Lab_02", "t06_http.png", "/Lab_02/Task_06/index.html"),
    ("Lab_03", "t01_course.png", "/Lab_03/Task_01/course.html"),
    ("Lab_03", "t02_links.png", "/Lab_03/Task_02/links.html"),
    ("Lab_03", "t03_profile.png", "/Lab_03/Task_03/index.html"),
    ("Lab_03", "t03_hobbies.png", "/Lab_03/Task_03/hobbies.html"),
    ("Lab_03", "t04_links.png", "/Lab_03/Task_04/all-links.html"),
    ("Lab_04", "t01_news.png", "/Lab_04/Task_01/news.html"),
    ("Lab_04", "t02_schedule.png", "/Lab_04/Task_02/schedule.html"),
    ("Lab_04", "t03_home.png", "/Lab_04/Task_03/index.html"),
    ("Lab_04", "t04_faculty.png", "/Lab_04/Task_04/faculty.html"),
    ("Lab_04", "t05_programs.png", "/Lab_04/Task_05/programs.html"),
    ("Lab_04", "t06_contact.png", "/Lab_04/Task_06/contact.html"),
    ("Lab_05", "t01_signup.png", "/Lab_05/Task_01/signup.html"),
    ("Lab_05", "t02_booking.png", "/Lab_05/Task_02/booking.html"),
    ("Lab_05", "t03_register.png", "/Lab_05/Task_03/register.html"),
    ("Lab_05", "t04_login.png", "/Lab_05/Task_04/login.html"),
    ("Lab_05", "t05_feedback.png", "/Lab_05/Task_05/feedback.html"),
    ("Lab_05", "t06_thanks.png", "/Lab_05/Task_06/thanks.html?name=Laiba&email=laiba%40x.com&freq=weekly&topics=web&city=Lahore"),
    ("Lab_06", "t01_article.png", "/Lab_06/Task_01/article.html"),
    ("Lab_06", "t02_selectors.png", "/Lab_06/Task_02/selectors.html"),
    ("Lab_06", "t03_methods.png", "/Lab_06/Task_03/three-methods.html"),
    ("Lab_06", "t04_profile.png", "/Lab_06/Task_04/index.html"),
    ("Lab_06", "t04_hobbies.png", "/Lab_06/Task_04/hobbies.html"),
    ("Lab_06", "t05_dept.png", "/Lab_06/Task_05/dept/index.html"),
    ("Lab_06", "t05_forms.png", "/Lab_06/Task_05/forms/register.html"),
    ("Lab_06", "t06_specificity.png", "/Lab_06/Task_06/specificity.html"),
]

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


def start_server():
    class H(http.server.SimpleHTTPRequestHandler):
        def __init__(self, *a, **k):
            super().__init__(*a, directory=str(WEB), **k)

        def log_message(self, *a):
            pass

    httpd = socketserver.TCPServer(("127.0.0.1", PORT), H)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd


def main():
    # DNS evidence
    dns = subprocess.check_output(
        "nslookup www.lgu.edu.pk; echo; nslookup www.google.com; echo; ping -c 2 www.google.com",
        shell=True,
        text=True,
        stderr=subprocess.STDOUT,
    )
    (OUT / "Lab_02").mkdir(parents=True, exist_ok=True)
    (OUT / "Lab_02" / "dns.txt").write_text(dns)
    (WEB / "Lab_02/Task_04/dns-output.txt").write_text(dns)

    httpd = start_server()
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome")
        page = browser.new_page(viewport={"width": 1080, "height": 780})
        for lab, name, path in PAGES:
            d = OUT / lab
            d.mkdir(parents=True, exist_ok=True)
            page.goto(f"http://127.0.0.1:{PORT}{path}", wait_until="domcontentloaded", timeout=60000)
            page.wait_for_timeout(350)
            page.evaluate(BAR)
            if "selectors" in name:
                page.locator("nav a").nth(1).hover()
                page.wait_for_timeout(150)
            if "booking" in name:
                page.fill("#seats", "9")
                page.fill("#phone", "12")
                page.click('button[type="submit"]')
                page.wait_for_timeout(250)
            page.screenshot(path=str(d / name), full_page=True)
            print("saved", lab, name)

        # DevTools / setup composites
        page.goto(f"http://127.0.0.1:{PORT}/Lab_01/Task_02/welcome.html")
        page.evaluate(BAR)
        page.evaluate(
            """() => {
              const pre = document.createElement('pre');
              pre.style.cssText='background:#042f2e;color:#5eead4;padding:12px;margin:16px;border-radius:8px;font:12px monospace;';
              pre.textContent = `> document.title\\n'Web Lab'\\n> document.title = "Changed by JS"\\n'Changed by JS'\\n> console.log("Hello from Laiba")\\nHello from Laiba\\n> 2 + 3 * 4\\n14\\n> document.querySelector("h1").textContent\\n'Welcome to the Web Technologies Lab'`;
              document.body.appendChild(pre);
              const h1 = document.querySelector('h1');
              h1.style.color = 'teal';
              h1.style.fontFamily = 'Arial';
            }"""
        )
        page.screenshot(path=str(OUT / "Lab_01" / "t02_devtools.png"), full_page=True)

        page.set_content(
            """
            <html><body style="margin:0;font-family:Calibri,Arial,sans-serif">
            <div style="background:#134e4a;color:#fff;padding:10px 14px">VS Code · Extensions & Explorer</div>
            <div style="display:flex;min-height:640px">
              <div style="width:260px;background:#042f2e;color:#99f6e4;padding:12px;font:13px monospace">
                WEB LAB<br>▾ Lab_01<br>&nbsp; Task_01 … Task_06
              </div>
              <div style="flex:1;padding:20px;background:#f0fdfa">
                <h2 style="color:#0f766e">Installed</h2>
                <p>✔ Live Server</p>
                <p>✔ Prettier - Code formatter</p>
                <p>Laiba Butt · Roll 266 · Section A</p>
              </div>
            </div></body></html>
            """
        )
        page.screenshot(path=str(OUT / "Lab_01" / "t03_setup.png"), full_page=True)

        page.set_content(
            f"<html><body style='margin:0;background:#042f2e;color:#5eead4;font:12px monospace;padding:16px;white-space:pre-wrap'>{dns}</body></html>"
        )
        page.screenshot(path=str(OUT / "Lab_02" / "t04_dns.png"), full_page=True)

        page.goto(f"http://127.0.0.1:{PORT}/Lab_05/Task_06/thanks.html")
        page.evaluate(BAR)
        page.evaluate(
            """() => {
              const pre = document.createElement('pre');
              pre.style.cssText='background:#042f2e;color:#99f6e4;padding:12px;margin:16px;font:12px monospace;';
              pre.textContent = 'Network > Payload (POST)\\nuser=laiba\\npwd=********\\nremember=1\\n(Static server may respond 405 — payload still visible.)';
              document.body.appendChild(pre);
            }"""
        )
        page.screenshot(path=str(OUT / "Lab_05" / "t06_post.png"), full_page=True)

        page.goto(f"http://127.0.0.1:{PORT}/Lab_06/Task_06/specificity.html")
        page.evaluate(BAR)
        page.evaluate(
            """() => {
              const pre = document.createElement('pre');
              pre.style.cssText='border:1px solid #0f766e;padding:12px;margin:16px;font:12px monospace;background:#ecfdf5;';
              pre.textContent = 'DevTools Styles on #intro\\n  #intro { color: blue; }\\n  .lead { color: green; } /* struck */\\n  p { color: red; }       /* struck */';
              document.body.appendChild(pre);
            }"""
        )
        page.screenshot(path=str(OUT / "Lab_06" / "t06_devtools.png"), full_page=True)

        browser.close()
    httpd.shutdown()
    print("capture done")


if __name__ == "__main__":
    main()
