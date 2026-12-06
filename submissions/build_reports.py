#!/usr/bin/env python3
"""Build filled lab report HTML files and print them to PDF with Chrome."""
from __future__ import annotations

import html
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WEB = ROOT / "labs" / "WebLab"
SHOTS = ROOT / "submissions" / "screenshots"
REPORTS = ROOT / "submissions" / "reports"
OUT = ROOT / "submissions"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

NAME = "Abdullah Imran"
ROLL = "398"
SECTION = "A"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace") if path.exists() else f"[missing: {path}]"


def code_block(title: str, path: Path) -> str:
    src = html.escape(read(path))
    return f"<h4>{html.escape(title)}</h4><pre class='code'>{src}</pre>"


def img(rel: str, caption: str = "") -> str:
    p = SHOTS / rel
    if not p.exists():
        return f"<p><em>Screenshot missing: {html.escape(rel)}</em></p>"
    # absolute file URL for Chrome print
    uri = p.resolve().as_uri()
    cap = f"<p class='cap'>{html.escape(caption)}</p>" if caption else ""
    return f"<figure class='shot'><img src='{uri}' alt='{html.escape(caption or rel)}'>{cap}</figure>"


def shell(css: str, body: str, title: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>{html.escape(title)}</title>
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
ul {{ margin-top: 0.3rem; }}
.answer {{ margin-bottom: 0.8rem; }}
</style>
</head>
<body>
{body}
</body>
</html>"""


def cover(lab_no: str, lab_title: str) -> str:
    return f"""
<div class="cover">
  <div class="uni">Lahore Garrison University</div>
  <div>Department of Computer Science</div>
  <p><strong>Web Development Technologies · CDE6501</strong></p>
  <h1>Laboratory Manual {lab_no}</h1>
  <p>{html.escape(lab_title)}</p>
  <div class="meta">
    <table>
      <tr><td><strong>Name</strong></td><td>{NAME}</td></tr>
      <tr><td><strong>Roll No.</strong></td><td>{ROLL}</td></tr>
      <tr><td><strong>Section</strong></td><td>{SECTION}</td></tr>
      <tr><td><strong>Instructor</strong></td><td>Areeb-ur-Rehman</td></tr>
    </table>
  </div>
</div>
"""


def task(title: str, *parts: str) -> str:
    return f"<div class='task'><h3>{html.escape(title)}</h3>" + "".join(parts) + "</div>"


def build_lab01() -> str:
    body = cover("1", "Development Environment Setup, First HTML Page and Browser Developer Tools")
    body += "<h2>3. Laboratory Tasks</h2>"
    body += task(
        "TASK 1: Creating and Running Your First Web Page",
        code_block("welcome.html", WEB / "Lab01/Task1/welcome.html"),
        img("Lab01/task1_welcome.png", "Browser output — welcome.html (address bar visible)"),
    )
    body += task(
        "TASK 2: Exploring the Page with Developer Tools",
        code_block("welcome.html (DevTools target)", WEB / "Lab01/Task2/welcome.html"),
        img("Lab01/task2_devtools.png", "Console commands + Elements style change (darkblue/Arial on h1)"),
    )
    body += "<h2>4. Conceptual Student Tasks</h2>"
    body += task(
        "TASK 3: Environment setup",
        code_block("README.txt", WEB / "Lab01/Task3/README.txt"),
        img("Lab01/task3_setup.png", "VS Code Extensions (Live Server, Prettier) and Lab01 folder tree"),
    )
    body += task(
        "TASK 4: My first HTML page",
        code_block("index.html", WEB / "Lab01/Task4/index.html"),
        img("Lab01/task4_index.png", "Page shows name heading and About Me section"),
    )
    body += task(
        "TASK 5: file:// versus Live Server",
        code_block("notes.txt", WEB / "Lab01/Task5/notes.txt"),
        "<p><strong>Explanation:</strong> Live Server uses HTTP on 127.0.0.1 and auto-reloads on save; file:// opens the disk file with no server and no auto-reload.</p>",
    )
    body += task(
        "TASK 6: Exploring Developer Tools",
        code_block("index.html", WEB / "Lab01/Task6/index.html"),
        img("Lab01/task6_index.png", "Own page used for DevTools exploration"),
        img("Lab01/task2_devtools.png", "Elements / Console evidence"),
        "<p><strong>Why Elements changes disappeared after reload:</strong> DevTools edits only the live DOM/CSS in memory; they are not written back to the source file, so a reload restores the original HTML.</p>",
    )
    body += """
<h2>5. Critical Thinking Questions</h2>
<div class="answer"><strong>1. Purpose of &lt;!DOCTYPE html&gt;?</strong><br>
It tells the browser to parse the document in standards mode as an HTML5 document.</div>
<div class="answer"><strong>2. Head vs body elements?</strong><br>
Head: metadata such as &lt;title&gt; and &lt;meta charset&gt;. Body: visible content such as &lt;h1&gt; and &lt;p&gt;.</div>
<div class="answer"><strong>3. Why is the Live Server address different?</strong><br>
Double-click uses the file:// protocol; Live Server starts a local HTTP server so the address becomes http://127.0.0.1:port/…</div>
<div class="answer"><strong>4. Four DevTools panels and one use each</strong><br>
Elements — inspect/edit DOM and CSS; Console — run JS and view logs; Network — inspect HTTP requests; Sources — view/debug scripts.</div>
<h2>6. Conclusion</h2>
<p>I set up VS Code with Live Server and Prettier, created a valid HTML5 page, compared file:// with Live Server, and practised inspecting and temporarily editing a page with browser DevTools.</p>
"""
    return shell("", body, "398 Lab 01 Report")


def build_lab02() -> str:
    body = cover("2", "Inspecting URLs, DNS and HTTP Requests/Responses with Developer Tools")
    body += "<h2>3. Laboratory Tasks</h2>"
    body += task(
        "TASK 1: Dissecting a URL",
        code_block("url-dissection.txt", WEB / "Lab02/Task1/url-dissection.txt"),
    )
    body += task(
        "TASK 2: Reading Status Codes and Headers",
        code_block("index.html", WEB / "Lab02/Task2/index.html"),
        img("Lab02/task2_fetch.png", "Fetch demo page showing status codes"),
    )
    body += "<h2>4. Conceptual Student Tasks</h2>"
    body += task(
        "TASK 3: URL dissection",
        code_block("url-table.html", WEB / "Lab02/Task3/url-table.html"),
        img("Lab02/task3_url_table.png", "5-row URL dissection table"),
    )
    body += task(
        "TASK 4: DNS lookup",
        code_block("dns-notes.txt", WEB / "Lab02/Task4/dns-notes.txt"),
        img("Lab02/task4_dns.png", "nslookup and ping terminal output"),
        "<p>Large sites return multiple A records for load balancing; nslookup may show different IPs from that set.</p>",
    )
    body += task(
        "TASK 5: Inspecting a real website",
        code_block("network-notes.html", WEB / "Lab02/Task5/network-notes.html"),
        img("Lab02/task5_network_notes.png", "Filled Network inspection table"),
    )
    body += task(
        "TASK 6: Own page over HTTP and a 404",
        code_block("index.html", WEB / "Lab02/Task6/index.html"),
        img("Lab02/task6_own_page.png", "Own page over HTTP — status 200 path"),
        "<p>Missing path /nothing.html returns <strong>404</strong>. fetch() on the real page logs status 200 and content-type text/html.</p>",
    )
    body += """
<h2>5. Critical Thinking Questions</h2>
<div class="answer"><strong>1. Why is the fragment never sent to the server?</strong><br>
The fragment identifies a location inside the already-downloaded page; the browser strips it before sending the request.</div>
<div class="answer"><strong>2. GET vs POST</strong><br>
GET retrieves a resource and puts data in the URL (e.g. search). POST submits data in the request body (e.g. login).</div>
<div class="answer"><strong>3. What does 304 mean?</strong><br>
Not Modified — the cached copy is still valid, so the body is not re-downloaded, which saves bandwidth and speeds up reloads.</div>
<div class="answer"><strong>4. Three differences HTTP vs HTTPS</strong><br>
HTTPS encrypts with TLS; HTTPS authenticates the server with certificates; HTTPS defaults to port 443 while HTTP uses 80.</div>
<div class="answer"><strong>5. What happens when you type www.lgu.edu.pk and press Enter?</strong><br>
DNS resolves the name to an IP, TCP(+TLS) connects, the browser sends an HTTP GET, the server responds with HTML, then the browser requests linked CSS/JS/images and paints the page.</div>
<h2>6. Conclusion</h2>
<p>I dissected URLs, performed DNS lookups, inspected HTTP status codes and headers, and verified 200/404 behaviour for my own page served over HTTP.</p>
"""
    return shell("", body, "398 Lab 02 Report")


def build_lab03() -> str:
    body = cover("3", "Personal Profile Web Page: Headings, Text, Links, Images and Lists")
    body += "<h2>3. Laboratory Tasks</h2>"
    body += task(
        "TASK 1: Course Information Page",
        code_block("course.html", WEB / "Lab03/Task1/course.html"),
        img("Lab03/task1_course.png", "course.html in the browser"),
    )
    body += task(
        "TASK 2: Links and Images",
        code_block("links.html", WEB / "Lab03/Task2/links.html"),
        img("Lab03/task2_links.png", "links.html with image and link types"),
    )
    body += "<h2>4. Conceptual Student Tasks</h2>"
    body += task(
        "TASK 3: Profile page (index.html)",
        code_block("index.html", WEB / "Lab03/Task3/index.html"),
        img("Lab03/task3_profile.png", "Complete profile page"),
    )
    body += task(
        "TASK 4: Links of every kind",
        code_block("contact-links.html", WEB / "Lab03/Task4/contact-links.html"),
        img("Lab03/task4_contact.png", "Email, tel, absolute and relative links"),
    )
    body += task(
        "TASK 5: Second page (hobbies.html)",
        code_block("hobbies.html", WEB / "Lab03/Task3/hobbies.html"),
        img("Lab03/task3_hobbies.png", "Hobbies page with images and blockquote"),
    )
    body += """
<h2>5. Critical Thinking Questions</h2>
<div class="answer"><strong>1. Heading levels</strong><br>
Use one &lt;h1&gt; for the main title and nest lower levels without skipping (h2 then h3). Font size should be controlled with CSS, not by picking a lower heading.</div>
<div class="answer"><strong>2. Relative vs absolute links</strong><br>
Absolute links include the full URL (https://…). Relative links are paths from the current file (hobbies.html or ../Lab01/index.html).</div>
<div class="answer"><strong>3. Why is alt text mandatory?</strong><br>
Screen readers announce it, and browsers show it if the image fails to load.</div>
<div class="answer"><strong>4. Description lists</strong><br>
&lt;dl&gt; groups terms (&lt;dt&gt;) with their descriptions (&lt;dd&gt;), useful for contact details and glossaries.</div>
<h2>6. Conclusion</h2>
<p>I built course and links pages, then a multi-section personal profile with images, nested lists, a courses table, and a linked hobbies page using correct HTML text and link elements.</p>
"""
    return shell("", body, "398 Lab 03 Report")


def build_lab04() -> str:
    body = cover("4", "Semantic Website Structure, Tables and Multimedia: University Department Website")
    body += "<h2>3. Laboratory Tasks</h2>"
    body += task(
        "TASK 1: Semantic news page",
        code_block("news.html", WEB / "Lab04/Task1/news.html"),
        img("Lab04/task1_news.png", "news.html using semantic elements"),
    )
    body += task(
        "TASK 2: Exam schedule table and video",
        code_block("schedule.html", WEB / "Lab04/Task2/schedule.html"),
        img("Lab04/task2_schedule.png", "rowspan/colspan table and video player"),
    )
    body += "<h2>4. Conceptual Student Tasks</h2>"
    body += task(
        "TASK 3: Home page",
        code_block("index.html", WEB / "Lab04/Task3/index.html"),
        img("Lab04/task3_home.png", "Semantic department home page"),
    )
    body += task(
        "TASK 4: Faculty and timetable",
        code_block("faculty.html", WEB / "Lab04/Task4/faculty.html"),
        img("Lab04/task4_faculty.png", "Faculty table and lab timetable with spans"),
    )
    body += task(
        "TASK 5: Programs and multimedia",
        code_block("programs.html", WEB / "Lab04/Task5/programs.html"),
        img("Lab04/task5_programs.png", "Programs with figure and embedded video"),
    )
    body += task(
        "TASK 6: Contact page and validation",
        code_block("contact.html", WEB / "Lab04/Task6/contact.html"),
        img("Lab04/task6_contact.png", "Contact page with map iframe"),
        "<p><strong>Validation note:</strong> All four pages use HTML5 DOCTYPE, lang, a single &lt;main&gt;, semantic landmarks, and well-formed tables; structure was checked for validator-friendly markup (no layout tables, paired tags).</p>",
    )
    body += """
<h2>5. Critical Thinking Questions</h2>
<div class="answer"><strong>1. section vs article vs div</strong><br>
&lt;section&gt; is a thematic group with a heading; &lt;article&gt; is self-contained content; &lt;div&gt; is a generic container with no meaning.</div>
<div class="answer"><strong>2. Why not use tables for layout?</strong><br>
Tables are for tabular data. Layout tables hurt accessibility, responsiveness and maintainability; CSS should handle layout.</div>
<div class="answer"><strong>3. rowspan and colspan</strong><br>
rowspan merges cells vertically across rows; colspan merges cells horizontally across columns.</div>
<div class="answer"><strong>4. Two benefits of semantic HTML</strong><br>
Better accessibility for screen readers, and clearer structure for SEO and developers.</div>
<h2>6. Conclusion</h2>
<p>I built a multi-page semantic department website with proper tables (including spans), multimedia embeds, and a contact page with a map iframe.</p>
"""
    return shell("", body, "398 Lab 04 Report")


def build_lab05() -> str:
    body = cover("5", "HTML Forms: Student Registration, Login and Feedback Forms")
    body += "<h2>3. Laboratory Tasks</h2>"
    body += task(
        "TASK 1: Newsletter Sign-up Form",
        code_block("signup.html", WEB / "Lab05/Task1/signup.html"),
        img("Lab05/task1_signup.png", "signup.html form"),
        img("Lab05/task6_thanks_get.png", "Address bar after GET submit with name=value pairs"),
    )
    body += task(
        "TASK 2: Event Booking Form with HTML5 Validation",
        code_block("booking.html", WEB / "Lab05/Task2/booking.html"),
        img("Lab05/task2_booking.png", "booking.html showing validation for invalid seats/phone"),
    )
    body += "<h2>4. Conceptual Student Tasks</h2>"
    body += task(
        "TASK 3: Student registration form",
        code_block("register.html", WEB / "Lab05/Task3/register.html"),
        img("Lab05/task3_register.png", "register.html with fieldsets and validation attributes"),
    )
    body += task(
        "TASK 4: Login form",
        code_block("login.html", WEB / "Lab05/Task4/login.html"),
        img("Lab05/task4_login.png", "Compact login form (method=post)"),
    )
    body += task(
        "TASK 5: Feedback / contact form",
        code_block("feedback.html", WEB / "Lab05/Task5/feedback.html"),
        img("Lab05/task5_feedback.png", "Working feedback form"),
    )
    body += task(
        "TASK 6: Observe GET and POST",
        code_block("thanks.html", WEB / "Lab05/Task6/thanks.html"),
        img("Lab05/task6_thanks_get.png", "GET — query string visible in address bar"),
        img("Lab05/task6_post_payload.png", "POST — Network Payload fields (405 from static server is acceptable)"),
        "<p><strong>Difference:</strong> GET appends data to the URL; POST places data in the request body (safer for passwords).</p>",
    )
    body += """
<h2>5. Critical Thinking Questions</h2>
<div class="answer"><strong>1. Why must every control have a name?</strong><br>
The name becomes the key in the submitted name=value pairs; without it the control is not sent.</div>
<div class="answer"><strong>2. Radio vs checkbox</strong><br>
Use radios when exactly one option must be chosen; use checkboxes when multiple options may be selected.</div>
<div class="answer"><strong>3. Why never send passwords with GET?</strong><br>
GET puts data in the URL, history, logs and Referer headers — passwords would be exposed.</div>
<div class="answer"><strong>4. Why is HTML validation alone not enough?</strong><br>
It can be bypassed by editing the page or crafting requests; the server must still validate and sanitise all input.</div>
<h2>6. Conclusion</h2>
<p>I built sign-up, booking, registration, login and feedback forms with labels, fieldsets and HTML5 validation, and compared GET query strings with POST payloads.</p>
"""
    return shell("", body, "398 Lab 05 Report")


def build_lab06() -> str:
    body = cover("6", "Introduction to CSS: Selectors, Colours, Typography and External Stylesheets")
    body += "<h2>3. Laboratory Tasks</h2>"
    body += task(
        "TASK 1: Styling an Article with an External Stylesheet",
        code_block("article.html", WEB / "Lab06/Task1/article.html"),
        code_block("css/article.css", WEB / "Lab06/Task1/css/article.css"),
        img("Lab06/task1_article.png", "article.html styled by css/article.css"),
    )
    body += task(
        "TASK 2: Selectors, Pseudo-classes and Specificity",
        code_block("selectors.html", WEB / "Lab06/Task2/selectors.html"),
        code_block("selectors.css", WEB / "Lab06/Task2/selectors.css"),
        img("Lab06/task2_selectors.png", "Nav :hover, zebra rows, attribute selector, id wins colour"),
    )
    body += "<h2>4. Conceptual Student Tasks</h2>"
    body += task(
        "TASK 3: Three methods",
        code_block("three-methods.html", WEB / "Lab06/Task3/three-methods.html"),
        code_block("external.css", WEB / "Lab06/Task3/external.css"),
        img("Lab06/task3_methods.png", "Inline / internal / external demo"),
        "<p><strong>Conclusion:</strong> When the same property is set three ways, inline CSS wins.</p>",
    )
    body += task(
        "TASK 4: Style Lab 03 profile with external stylesheet",
        code_block("css/style.css", WEB / "Lab06/Task4/css/style.css"),
        img("Lab06/task4_profile.png", "Styled profile (shared css/style.css)"),
        img("Lab06/task4_hobbies.png", "Styled hobbies page from the same CSS file"),
    )
    body += task(
        "TASK 5: Style department site and forms",
        code_block("dept.css", WEB / "Lab06/Task5/dept/dept.css"),
        code_block("forms.css", WEB / "Lab06/Task5/forms/forms.css"),
        img("Lab06/task5_dept.png", "Styled department page"),
        img("Lab06/task5_forms.png", "Styled registration form with focus/fieldset styles"),
    )
    body += task(
        "TASK 6: Specificity investigation",
        code_block("specificity.html", WEB / "Lab06/Task6/specificity.html"),
        img("Lab06/task6_specificity.png", "Prediction table — text is blue"),
        img("Lab06/task6_devtools.png", "DevTools struck-through lower-specificity rules"),
    )
    body += """
<h2>5. Critical Thinking Questions</h2>
<div class="answer"><strong>1. Three ways of applying CSS — which is preferred?</strong><br>
Inline, internal (&lt;style&gt;), and external (&lt;link&gt;). External is preferred because one file can style the whole site and is easier to maintain.</div>
<div class="answer"><strong>2. Specificity of #nav ul li a:hover and .card p</strong><br>
#nav ul li a:hover → 1-1-3 (one id, one pseudo-class, three elements).<br>
.card p → 0-1-1 (one class, one element).</div>
<div class="answer"><strong>3. Class vs id</strong><br>
Classes are reusable on many elements; an id must be unique and has higher specificity.</div>
<div class="answer"><strong>4. em vs rem</strong><br>
em is relative to the parent’s font-size; rem is relative to the root (html) font-size.</div>
<h2>6. Conclusion</h2>
<p>I practised external stylesheets, selectors and pseudo-classes, compared the three CSS methods, styled prior lab pages, and verified that ID specificity beats class and element rules.</p>
"""
    return shell("", body, "398 Lab 06 Report")


def html_to_pdf(html_path: Path, pdf_path: Path) -> None:
    subprocess.run(
        [
            CHROME,
            "--headless=new",
            "--disable-gpu",
            "--no-pdf-header-footer",
            f"--print-to-pdf={pdf_path}",
            html_path.resolve().as_uri(),
        ],
        check=True,
        capture_output=True,
    )


def main():
    REPORTS.mkdir(parents=True, exist_ok=True)
    builders = {
        "01": build_lab01,
        "02": build_lab02,
        "03": build_lab03,
        "04": build_lab04,
        "05": build_lab05,
        "06": build_lab06,
    }
    for num, fn in builders.items():
        html_path = REPORTS / f"398_Lab{num}.html"
        pdf_path = OUT / f"398_Lab{num}.pdf"
        html_path.write_text(fn(), encoding="utf-8")
        html_to_pdf(html_path, pdf_path)
        print("wrote", pdf_path, "size", pdf_path.stat().st_size)


if __name__ == "__main__":
    main()
