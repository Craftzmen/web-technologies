#!/usr/bin/env python3
"""Build teal card-layout PDF reports for Laiba Butt."""
from __future__ import annotations

import html
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WEB = ROOT / "WebLab"
SHOTS = ROOT / "screenshots"
REPORTS = ROOT / "reports"
PDFS = ROOT / "pdfs"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
NAME, ROLL, SECTION = "Laiba Butt", "266", "A"

CSS = """
@page { size: A4; margin: 14mm 12mm; }
* { box-sizing: border-box; }
body {
  font-family: Calibri, Arial, Helvetica, sans-serif;
  font-size: 10.5pt;
  line-height: 1.4;
  color: #134e4a;
  margin: 0;
}
.band {
  background: #0f766e;
  color: #ecfdf5;
  padding: 14px 18px;
  margin: -2mm -2mm 18px -2mm;
}
.band h1 { margin: 0; font-size: 16pt; color: #fff; border: 0; padding: 0; }
.band .sub { opacity: 0.9; font-size: 10pt; margin-top: 4px; }
.student {
  background: #f0fdfa;
  border: 1px solid #99f6e4;
  border-radius: 10px;
  padding: 10px 14px;
  margin-bottom: 18px;
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 4px 18px;
}
.student strong { color: #0f766e; }
h2 {
  font-size: 13pt;
  color: #0f766e;
  border-left: 5px solid #0f766e;
  padding-left: 10px;
  margin: 1.3rem 0 0.7rem;
}
.card {
  background: #fff;
  border: 1px solid #99f6e4;
  border-radius: 12px;
  margin: 0.9rem 0 1.1rem;
  overflow: hidden;
  page-break-inside: avoid;
}
.card-head {
  background: #ccfbf1;
  color: #0f766e;
  font-weight: 700;
  padding: 8px 12px;
  font-size: 11pt;
}
.card-body { padding: 10px 12px 12px; }
.label {
  display: inline-block;
  background: #0f766e;
  color: #fff;
  font-size: 8pt;
  letter-spacing: 0.04em;
  text-transform: uppercase;
  padding: 2px 8px;
  border-radius: 999px;
  margin: 8px 0 4px;
}
.src-wrap { border: 1px solid #134e4a; border-radius: 8px; overflow: hidden; margin: 6px 0 10px; }
.src-bar { background: #134e4a; color: #99f6e4; font: 8.5pt/1.3 ui-monospace, Menlo, Consolas, monospace; padding: 5px 10px; }
.src-wrap pre {
  margin: 0;
  background: #042f2e;
  color: #ecfdf5;
  padding: 10px;
  font: 8pt/1.35 ui-monospace, Menlo, Consolas, monospace;
  white-space: pre-wrap;
  word-break: break-word;
}
.shot {
  border: 1px solid #99f6e4;
  border-radius: 10px;
  overflow: hidden;
  margin: 8px 0;
}
.shot img { display: block; width: 100%; height: auto; }
.shot .cap {
  background: #0f766e;
  color: #ecfdf5;
  font-size: 8.5pt;
  padding: 5px 10px;
  margin: 0;
}
dl.qa { margin: 0.4rem 0 1rem; }
dl.qa dt {
  font-weight: 700;
  color: #0f766e;
  margin-top: 0.65rem;
}
dl.qa dd { margin: 0.2rem 0 0 0; color: #334155; }
.conclusion {
  background: #f0fdfa;
  border-left: 5px solid #f59e0b;
  padding: 10px 12px;
  border-radius: 0 8px 8px 0;
}
"""


def esc(s: str) -> str:
    return html.escape(s)


def read(p: Path) -> str:
    return p.read_text(encoding="utf-8", errors="replace") if p.exists() else f"[missing {p.name}]"


def src(label: str, path: Path) -> str:
    return (
        f"<div class='label'>Source</div>"
        f"<div class='src-wrap'><div class='src-bar'>Source · {esc(label)}</div>"
        f"<pre>{esc(read(path))}</pre></div>"
    )


def shot(rel: str, caption: str) -> str:
    p = SHOTS / rel
    if not p.exists():
        return f"<p><em>Missing screenshot: {esc(rel)}</em></p>"
    return (
        f"<div class='label'>Output</div>"
        f"<figure class='shot'><img src='{p.resolve().as_uri()}' alt='{esc(caption)}'>"
        f"<p class='cap'>{esc(caption)}</p></figure>"
    )


def card(title: str, *parts: str) -> str:
    return f"<section class='card'><div class='card-head'>{esc(title)}</div><div class='card-body'>{''.join(parts)}</div></section>"


def cover(lab: str, title: str) -> str:
    return f"""
<div class="band">
  <h1>Laboratory Manual {lab}</h1>
  <div class="sub">Lahore Garrison University · Department of Computer Science · CDE6501</div>
  <div class="sub">{esc(title)}</div>
</div>
<div class="student">
  <div><strong>Name</strong><br>{NAME}</div>
  <div><strong>Roll No.</strong><br>{ROLL}</div>
  <div><strong>Section</strong><br>{SECTION}</div>
  <div><strong>Instructor</strong><br>Areeb-ur-Rehman</div>
</div>
"""


def doc(title: str, body: str) -> str:
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><title>{esc(title)}</title>
<style>{CSS}</style></head><body>{body}</body></html>"""


def lab01() -> str:
    b = cover("01", "Development Environment, First HTML Page & DevTools")
    b += "<h2>Laboratory Tasks</h2>"
    b += card("Task 01 — First web page", src("welcome.html", WEB / "Lab_01/Task_01/welcome.html"), shot("Lab_01/t01_welcome.png", "Browser output with address bar"))
    b += card("Task 02 — Developer Tools", src("welcome.html", WEB / "Lab_01/Task_02/welcome.html"), shot("Lab_01/t02_devtools.png", "Console + Elements style edits"))
    b += "<h2>Conceptual Student Tasks</h2>"
    b += card("Task 03 — Environment setup", src("setup-notes.txt", WEB / "Lab_01/Task_03/setup-notes.txt"), shot("Lab_01/t03_setup.png", "Extensions and folder tree"))
    b += card("Task 04 — My first HTML page", src("index.html", WEB / "Lab_01/Task_04/index.html"), shot("Lab_01/t04_index.png", "Name heading and About Me"))
    b += card("Task 05 — file:// vs Live Server", src("file-vs-liveserver.txt", WEB / "Lab_01/Task_05/file-vs-liveserver.txt"))
    b += card(
        "Task 06 — Exploring DevTools",
        src("index.html", WEB / "Lab_01/Task_06/index.html"),
        shot("Lab_01/t06_index.png", "Practice page"),
        "<p>Elements edits disappear on reload because they change the live DOM only, not the saved file.</p>",
    )
    b += """
<h2>Critical Thinking Questions</h2>
<dl class="qa">
  <dt>Q1. Purpose of &lt;!DOCTYPE html&gt;?</dt>
  <dd>Puts the browser into HTML5 standards mode.</dd>
  <dt>Q2. Head vs body?</dt>
  <dd>Head holds metadata (&lt;title&gt;, &lt;meta&gt;). Body holds visible content (&lt;h1&gt;, &lt;p&gt;).</dd>
  <dt>Q3. Why does Live Server change the address?</dt>
  <dd>It serves files over HTTP (http://127.0.0.1:…); double-click uses file://.</dd>
  <dt>Q4. Four DevTools panels</dt>
  <dd>Elements (DOM/CSS), Console (JS), Network (HTTP), Sources (scripts).</dd>
</dl>
<h2>Conclusion</h2>
<div class="conclusion">I installed VS Code tooling, wrote a valid HTML5 page, compared file:// with Live Server, and practised temporary edits in DevTools.</div>
"""
    return doc("266 Lab Manual 01", b)


def lab02() -> str:
    b = cover("02", "URLs, DNS and HTTP with Developer Tools")
    b += "<h2>Laboratory Tasks</h2>"
    b += card("Task 01 — Dissecting a URL", src("url-parts.txt", WEB / "Lab_02/Task_01/url-parts.txt"))
    b += card("Task 02 — Status codes via fetch", src("index.html", WEB / "Lab_02/Task_02/index.html"), shot("Lab_02/t02_fetch.png", "200 and 404 statuses"))
    b += "<h2>Conceptual Student Tasks</h2>"
    b += card("Task 03 — URL table", src("url-table.html", WEB / "Lab_02/Task_03/url-table.html"), shot("Lab_02/t03_urls.png", "Five-row dissection table"))
    b += card("Task 04 — DNS lookup", src("dns-notes.txt", WEB / "Lab_02/Task_04/dns-notes.txt"), shot("Lab_02/t04_dns.png", "nslookup / ping output"))
    b += card("Task 05 — Network inspection", src("network-summary.html", WEB / "Lab_02/Task_05/network-summary.html"), shot("Lab_02/t05_network.png", "Summary table for LGU site"))
    b += card("Task 06 — Own page 200 / 404", src("index.html", WEB / "Lab_02/Task_06/index.html"), shot("Lab_02/t06_http.png", "Own page over HTTP"))
    b += """
<h2>Critical Thinking Questions</h2>
<dl class="qa">
  <dt>Q1. Why is the fragment never sent?</dt>
  <dd>It only positions content inside the page after download; the browser omits it from the request.</dd>
  <dt>Q2. GET vs POST</dt>
  <dd>GET retrieves data (often via query string). POST sends data in the body (e.g. login).</dd>
  <dt>Q3. Meaning of 304?</dt>
  <dd>Not Modified — cached copy is reused, so less data is transferred.</dd>
  <dt>Q4. HTTP vs HTTPS (three differences)</dt>
  <dd>Encryption, certificate authentication, default ports 80 vs 443.</dd>
  <dt>Q5. Typing www.lgu.edu.pk and pressing Enter</dt>
  <dd>DNS → TCP/TLS → HTTP GET → HTML response → more requests for CSS/JS/images → render.</dd>
</dl>
<h2>Conclusion</h2>
<div class="conclusion">I broke down URLs, ran DNS lookups, and verified HTTP statuses for both a real site and my local page.</div>
"""
    return doc("266 Lab Manual 02", b)


def lab03() -> str:
    b = cover("03", "Personal Profile: Headings, Text, Links, Images, Lists")
    b += "<h2>Laboratory Tasks</h2>"
    b += card("Task 01 — Course page", src("course.html", WEB / "Lab_03/Task_01/course.html"), shot("Lab_03/t01_course.png", "course.html"))
    b += card("Task 02 — Links and images", src("links.html", WEB / "Lab_03/Task_02/links.html"), shot("Lab_03/t02_links.png", "links.html"))
    b += "<h2>Conceptual Student Tasks</h2>"
    b += card("Task 03 — Profile index.html", src("index.html", WEB / "Lab_03/Task_03/index.html"), shot("Lab_03/t03_profile.png", "Profile page"))
    b += card("Task 04 — Every link type", src("all-links.html", WEB / "Lab_03/Task_04/all-links.html"), shot("Lab_03/t04_links.png", "mailto, tel, absolute, relative"))
    b += card("Task 05 — hobbies.html", src("hobbies.html", WEB / "Lab_03/Task_03/hobbies.html"), shot("Lab_03/t03_hobbies.png", "Hobbies page"))
    b += """
<h2>Critical Thinking Questions</h2>
<dl class="qa">
  <dt>Q1. Heading levels</dt>
  <dd>One &lt;h1&gt; for the page title; nest without skipping levels. Size belongs to CSS.</dd>
  <dt>Q2. Relative vs absolute links</dt>
  <dd>Absolute include the full URL; relative paths are from the current file.</dd>
  <dt>Q3. Why alt text?</dt>
  <dd>Accessibility for screen readers and fallback when images fail.</dd>
  <dt>Q4. Description lists</dt>
  <dd>&lt;dl&gt;/&lt;dt&gt;/&lt;dd&gt; pair terms with descriptions (good for contacts).</dd>
</dl>
<h2>Conclusion</h2>
<div class="conclusion">I built course and profile pages with formatting tags, nested lists, images, and working navigation to hobbies.</div>
"""
    return doc("266 Lab Manual 03", b)


def lab04() -> str:
    b = cover("04", "Semantic Website, Tables & Multimedia")
    b += "<h2>Laboratory Tasks</h2>"
    b += card("Task 01 — Semantic news", src("news.html", WEB / "Lab_04/Task_01/news.html"), shot("Lab_04/t01_news.png", "news.html"))
    b += card("Task 02 — Schedule + video", src("schedule.html", WEB / "Lab_04/Task_02/schedule.html"), shot("Lab_04/t02_schedule.png", "Table spans and video"))
    b += "<h2>Conceptual Student Tasks</h2>"
    b += card("Task 03 — Home", src("index.html", WEB / "Lab_04/Task_03/index.html"), shot("Lab_04/t03_home.png", "Semantic home"))
    b += card("Task 04 — Faculty tables", src("faculty.html", WEB / "Lab_04/Task_04/faculty.html"), shot("Lab_04/t04_faculty.png", "Faculty + timetable"))
    b += card("Task 05 — Programs + media", src("programs.html", WEB / "Lab_04/Task_05/programs.html"), shot("Lab_04/t05_programs.png", "Programs with iframe"))
    b += card("Task 06 — Contact + map", src("contact.html", WEB / "Lab_04/Task_06/contact.html"), shot("Lab_04/t06_contact.png", "Contact with map"), "<p>Pages use HTML5 DOCTYPE, lang, single main, and semantic landmarks for validator-friendly structure.</p>")
    b += """
<h2>Critical Thinking Questions</h2>
<dl class="qa">
  <dt>Q1. section vs article vs div</dt>
  <dd>section = thematic group; article = self-contained piece; div = generic box.</dd>
  <dt>Q2. Why avoid layout tables?</dt>
  <dd>They harm accessibility and responsive design; CSS should handle layout.</dd>
  <dt>Q3. rowspan / colspan</dt>
  <dd>Merge cells vertically / horizontally.</dd>
  <dt>Q4. Benefits of semantic HTML</dt>
  <dd>Better accessibility and clearer meaning for SEO/developers.</dd>
</dl>
<h2>Conclusion</h2>
<div class="conclusion">I assembled a multi-page semantic department site with spanned tables and embedded media.</div>
"""
    return doc("266 Lab Manual 04", b)


def lab05() -> str:
    b = cover("05", "HTML Forms: Registration, Login & Feedback")
    b += "<h2>Laboratory Tasks</h2>"
    b += card("Task 01 — Newsletter signup", src("signup.html", WEB / "Lab_05/Task_01/signup.html"), shot("Lab_05/t01_signup.png", "signup.html"), shot("Lab_05/t06_thanks.png", "GET query in address bar"))
    b += card("Task 02 — Booking validation", src("booking.html", WEB / "Lab_05/Task_02/booking.html"), shot("Lab_05/t02_booking.png", "Invalid seats/phone messages"))
    b += "<h2>Conceptual Student Tasks</h2>"
    b += card("Task 03 — Registration", src("register.html", WEB / "Lab_05/Task_03/register.html"), shot("Lab_05/t03_register.png", "Fieldsets + validation"))
    b += card("Task 04 — Login (POST)", src("login.html", WEB / "Lab_05/Task_04/login.html"), shot("Lab_05/t04_login.png", "Login form"))
    b += card("Task 05 — Feedback", src("feedback.html", WEB / "Lab_05/Task_05/feedback.html"), shot("Lab_05/t05_feedback.png", "Feedback form"))
    b += card("Task 06 — GET vs POST", src("thanks.html", WEB / "Lab_05/Task_06/thanks.html"), shot("Lab_05/t06_thanks.png", "GET query string"), shot("Lab_05/t06_post.png", "POST payload note"), "<p>GET puts data in the URL; POST keeps it in the request body.</p>")
    b += """
<h2>Critical Thinking Questions</h2>
<dl class="qa">
  <dt>Q1. Why does every control need name?</dt>
  <dd>Without name, the value is not included in the submitted data.</dd>
  <dt>Q2. Radio vs checkbox</dt>
  <dd>Radios: choose one. Checkboxes: choose many.</dd>
  <dt>Q3. Why not passwords via GET?</dt>
  <dd>They would appear in URLs, history and logs.</dd>
  <dt>Q4. Why HTML validation is not enough</dt>
  <dd>It can be bypassed; servers must validate again.</dd>
</dl>
<h2>Conclusion</h2>
<div class="conclusion">I built labelled, validated forms and compared GET address-bar data with POST payloads.</div>
"""
    return doc("266 Lab Manual 05", b)


def lab06() -> str:
    b = cover("06", "CSS Fundamentals: Selectors, Typography, External Sheets")
    b += "<h2>Laboratory Tasks</h2>"
    b += card("Task 01 — External article stylesheet", src("article.html", WEB / "Lab_06/Task_01/article.html"), src("article.css", WEB / "Lab_06/Task_01/css/article.css"), shot("Lab_06/t01_article.png", "Styled article"))
    b += card("Task 02 — Selectors & pseudo-classes", src("selectors.html", WEB / "Lab_06/Task_02/selectors.html"), src("selectors.css", WEB / "Lab_06/Task_02/selectors.css"), shot("Lab_06/t02_selectors.png", "Hover, zebra rows, id colour"))
    b += "<h2>Conceptual Student Tasks</h2>"
    b += card("Task 03 — Three methods", src("three-methods.html", WEB / "Lab_06/Task_03/three-methods.html"), shot("Lab_06/t03_methods.png", "Inline vs internal vs external"), "<p>Conclusion: inline wins when the same property is set three ways.</p>")
    b += card("Task 04 — Style Lab 03 profile", src("style.css", WEB / "Lab_06/Task_04/css/style.css"), shot("Lab_06/t04_profile.png", "Shared stylesheet on profile"), shot("Lab_06/t04_hobbies.png", "Same CSS on hobbies"))
    b += card("Task 05 — Dept + forms CSS", src("dept.css", WEB / "Lab_06/Task_05/dept/dept.css"), src("forms.css", WEB / "Lab_06/Task_05/forms/forms.css"), shot("Lab_06/t05_dept.png", "Styled department"), shot("Lab_06/t05_forms.png", "Styled form"))
    b += card("Task 06 — Specificity", src("specificity.html", WEB / "Lab_06/Task_06/specificity.html"), shot("Lab_06/t06_specificity.png", "Blue text prediction"), shot("Lab_06/t06_devtools.png", "Struck-through lower rules"))
    b += """
<h2>Critical Thinking Questions</h2>
<dl class="qa">
  <dt>Q1. Three ways to apply CSS — preferred?</dt>
  <dd>Inline, internal, external. External is preferred for reuse and maintenance.</dd>
  <dt>Q2. Specificity of #nav ul li a:hover and .card p</dt>
  <dd>#nav ul li a:hover → 1-1-3. .card p → 0-1-1.</dd>
  <dt>Q3. Class vs id</dt>
  <dd>Classes are reusable; ids are unique and stronger in specificity.</dd>
  <dt>Q4. em vs rem</dt>
  <dd>em follows the parent font-size; rem follows the root.</dd>
</dl>
<h2>Conclusion</h2>
<div class="conclusion">I practised external CSS, selectors, cascade order, and confirmed that ID specificity beats class and element rules.</div>
"""
    return doc("266 Lab Manual 06", b)


def to_pdf(html_path: Path, pdf_path: Path) -> None:
    subprocess.run(
        [CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={pdf_path}", html_path.resolve().as_uri()],
        check=True,
        capture_output=True,
    )


def main() -> None:
    REPORTS.mkdir(parents=True, exist_ok=True)
    PDFS.mkdir(parents=True, exist_ok=True)
    builders = {
        "01": lab01,
        "02": lab02,
        "03": lab03,
        "04": lab04,
        "05": lab05,
        "06": lab06,
    }
    for num, fn in builders.items():
        h = REPORTS / f"266_LabManual_{num}.html"
        p = PDFS / f"266_LabManual_{num}.pdf"
        h.write_text(fn(), encoding="utf-8")
        to_pdf(h, p)
        print("pdf", p.name, p.stat().st_size)


if __name__ == "__main__":
    main()
