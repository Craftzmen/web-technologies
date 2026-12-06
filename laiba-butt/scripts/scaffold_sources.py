#!/usr/bin/env python3
"""Write personalized Lab_01–Lab_06 sources for Laiba Butt."""
from __future__ import annotations

import struct
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "WebLab"
NAME = "Laiba Butt"
ROLL = "266"


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.strip() + "\n", encoding="utf-8")
    print("wrote", path.relative_to(ROOT.parent))


def png(path: Path, w: int, h: int, rgb: tuple[int, int, int]) -> None:
    r, g, b = rgb
    raw = b"".join(b"\x00" + bytes([r, g, b]) * w for _ in range(h))

    def chunk(tag: bytes, data: bytes) -> bytes:
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    ihdr = struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)
    data = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b"")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)


def main() -> None:
    # Lab 01
    write(
        ROOT / "Lab_01/Task_01/welcome.html",
        f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Web Lab</title>
</head>
<body>
  <!-- First page by {NAME} ({ROLL}) -->
  <h1>Welcome to the Web Technologies Lab</h1>
  <p>Hello! This page was created by {NAME} for Laboratory Manual 1.</p>
  <hr>
</body>
</html>""",
    )
    write(ROOT / "Lab_01/Task_02/welcome.html", (ROOT / "Lab_01/Task_01/welcome.html").read_text())
    write(
        ROOT / "Lab_01/Task_03/setup-notes.txt",
        f"""Lab Manual 1 — Task 3 Environment Setup
Student: {NAME} | Roll: {ROLL} | Section: A

Installed VS Code extensions:
- Live Server
- Prettier - Code formatter

Folder tree:
WebLab/
  Lab_01/
    Task_01/ … Task_06/

Format On Save: ON · Default formatter: Prettier""",
    )
    write(
        ROOT / "Lab_01/Task_04/index.html",
        f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Lab 01 - {NAME}</title>
</head>
<body>
  <!-- Emmet ! boilerplate -->
  <h1>{NAME}</h1>
  <h2>About Me</h2>
  <p>
    I am a Computer Science student at Lahore Garrison University. I like designing
    clean web pages and learning how browsers work.
  </p>
  <p>
    Course: Web Development Technologies (CDE6501).<br>
    Roll number {ROLL}. I enjoy practical lab exercises.
  </p>
  <hr>
</body>
</html>""",
    )
    write(
        ROOT / "Lab_01/Task_05/file-vs-liveserver.txt",
        f"""Lab Manual 1 — Task 5
{NAME} | {ROLL}

file:// address:
file:///…/laiba-butt/WebLab/Lab_01/Task_04/index.html

Live Server address:
http://127.0.0.1:5500/Lab_01/Task_04/index.html

Difference:
Live Server serves the file over HTTP and reloads after save.
Opening with file:// reads from disk only and does not auto-reload.""",
    )
    write(
        ROOT / "Lab_01/Task_06/index.html",
        f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Lab 01 - {NAME}</title>
</head>
<body>
  <h1>{NAME}</h1>
  <h2>About Me</h2>
  <p>DevTools practice page for Elements and Console panels.</p>
  <p>Any temporary style edits vanish after a full reload.</p>
  <hr>
</body>
</html>""",
    )

    # Lab 02
    write(
        ROOT / "Lab_02/Task_01/url-parts.txt",
        """URL: https://www.lgu.edu.pk:443/admissions/programs.html?dept=cs&year=2026#fees

Scheme   : https
Host     : www.lgu.edu.pk
Port     : 443
Path     : /admissions/programs.html
Query    : ?dept=cs&year=2026
Fragment : #fees""",
    )
    write(
        ROOT / "Lab_02/Task_02/index.html",
        f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Fetch Status Demo — {NAME}</title>
</head>
<body>
  <h1>HTTP Status Demo</h1>
  <p>Prepared by {NAME}. Check Console / page output for fetch results.</p>
  <pre id="log">Loading…</pre>
  <script>
    (async () => {{
      const log = document.getElementById('log');
      const ok = await fetch(location.pathname);
      log.textContent = 'Status: ' + ok.status + ' ' + ok.statusText +
        '\\ncontent-type: ' + ok.headers.get('content-type');
      const miss = await fetch('missing-page.html');
      log.textContent += '\\nStatus: ' + miss.status;
    }})();
  </script>
</body>
</html>""",
    )
    write(
        ROOT / "Lab_02/Task_03/url-table.html",
        f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>URL Table — {NAME}</title>
  <style>
    body {{ font-family: Calibri, Arial, sans-serif; margin: 1.5rem; }}
    table {{ border-collapse: collapse; width: 100%; font-size: 0.9rem; }}
    th, td {{ border: 1px solid #94a3b8; padding: 7px; text-align: left; }}
    th {{ background: #0f766e; color: #fff; }}
  </style>
</head>
<body>
  <h1>URL Dissection Table</h1>
  <p>{NAME} · Roll {ROLL} · Section A</p>
  <table>
    <thead>
      <tr><th>URL</th><th>Scheme</th><th>Host</th><th>Port</th><th>Path</th><th>Query</th><th>Fragment</th></tr>
    </thead>
    <tbody>
      <tr><td>https://www.lgu.edu.pk/</td><td>https</td><td>www.lgu.edu.pk</td><td>default</td><td>/</td><td>none</td><td>none</td></tr>
      <tr><td>http://127.0.0.1:5500/Lab_01/index.html</td><td>http</td><td>127.0.0.1</td><td>5500</td><td>/Lab_01/index.html</td><td>none</td><td>none</td></tr>
      <tr><td>https://www.google.com/search?q=web+development&amp;hl=en</td><td>https</td><td>www.google.com</td><td>default</td><td>/search</td><td>?q=web+development&amp;hl=en</td><td>none</td></tr>
      <tr><td>https://en.wikipedia.org/wiki/HTTP#Status_codes</td><td>https</td><td>en.wikipedia.org</td><td>default</td><td>/wiki/HTTP</td><td>none</td><td>#Status_codes</td></tr>
      <tr><td>https://www.youtube.com/watch?v=abc123&amp;t=60s</td><td>https</td><td>www.youtube.com</td><td>default</td><td>/watch</td><td>?v=abc123&amp;t=60s</td><td>none</td></tr>
    </tbody>
  </table>
</body>
</html>""",
    )
    write(
        ROOT / "Lab_02/Task_04/dns-notes.txt",
        f"""DNS Lookup notes — {NAME} ({ROLL})

Commands: nslookup / ping for www.lgu.edu.pk and www.google.com

Large sites publish several A records. Resolvers may return different IPs
from that set because of caching (TTL) and load balancing.""",
    )
    write(
        ROOT / "Lab_02/Task_05/network-summary.html",
        f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Network Summary — {NAME}</title>
  <style>
    body {{ font-family: Calibri, Arial, sans-serif; margin: 1.5rem; }}
    table {{ border-collapse: collapse; width: 100%; }}
    th, td {{ border: 1px solid #94a3b8; padding: 8px; }}
    th {{ background: #0f766e; color: #fff; }}
  </style>
</head>
<body>
  <h1>Network Panel Summary</h1>
  <p>Target: https://www.lgu.edu.pk — recorded by {NAME}</p>
  <table>
    <tr><th>Field</th><th>Value</th></tr>
    <tr><td>Method</td><td>GET</td></tr>
    <tr><td>Document status</td><td>200 OK</td></tr>
    <tr><td>Content-Type</td><td>text/html</td></tr>
    <tr><td>http (no s)</td><td>Redirect to https (301/302 + Location)</td></tr>
    <tr><td>Disable cache</td><td>Higher transfer size; fewer 304 hits</td></tr>
  </table>
</body>
</html>""",
    )
    write(
        ROOT / "Lab_02/Task_06/index.html",
        f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Own Page HTTP — {NAME}</title>
</head>
<body>
  <h1>Lab 02 Task 6</h1>
  <p>Page by {NAME} for Network / fetch checks.</p>
  <p id="out">…</p>
  <script>
    fetch(location.pathname).then(r => {{
      document.getElementById('out').textContent = r.status + ' · ' + r.headers.get('content-type');
      console.log(r.status, r.headers.get('content-type'));
    }});
  </script>
</body>
</html>""",
    )

    # Lab 03
    write(
        ROOT / "Lab_03/Task_01/course.html",
        f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Course Info — {NAME}</title>
</head>
<body>
  <h1>Web Development Technologies</h1>
  <h2>Code: <abbr title="Course Designation">CDE6501</abbr></h2>
  <p>
    We study <strong>HTML</strong>, <em>structure</em>, and styling basics.
    Completing each <mark>lab manual</mark> is required.
  </p>
  <h3>Topics covered so far</h3>
  <ol>
    <li>Environment &amp; DevTools</li>
    <li>HTTP &amp; DNS</li>
    <li>Profile pages
      <ul>
        <li>Text formatting</li>
        <li>Links &amp; images</li>
      </ul>
    </li>
    <li>Semantic sites</li>
    <li>Forms</li>
    <li>CSS foundations</li>
  </ol>
  <p>Prepared by {NAME}.</p>
</body>
</html>""",
    )
    write(
        ROOT / "Lab_03/Task_02/links.html",
        f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Links Demo — {NAME}</title>
</head>
<body>
  <h1>Links &amp; Images</h1>
  <img src="https://images.unsplash.com/photo-1494790108377-be9c29b29330?auto=format&amp;fit=crop&amp;w=200&amp;h=200&amp;q=80"
       alt="Portrait representing {NAME}" width="200" height="200">
  <ul>
    <li><a href="https://www.lgu.edu.pk" target="_blank" rel="noopener">LGU (external)</a></li>
    <li><a href="../Task_01/course.html">Course page (relative)</a></li>
    <li><a href="mailto:laiba.butt@example.com">Email {NAME}</a></li>
    <li><a href="#footer-note">Jump to note</a></li>
  </ul>
  <p style="margin-top:35vh">Scrolling space…</p>
  <section id="footer-note"><h2>Note</h2><p>In-page anchor reached.</p></section>
</body>
</html>""",
    )

    png(ROOT / "Lab_03/Task_03/images/profile.png", 200, 200, (15, 118, 110))
    png(ROOT / "Lab_03/Task_03/images/hobby1.png", 320, 200, (20, 184, 166))
    png(ROOT / "Lab_03/Task_03/images/hobby2.png", 320, 200, (13, 148, 136))
    import subprocess

    for src in (ROOT / "Lab_03/Task_03/images").glob("*.png"):
        subprocess.run(["sips", "-s", "format", "jpeg", str(src), "--out", str(src.with_suffix(".jpg"))], check=False, capture_output=True)
    for name in ("hobby1", "hobby2"):
        jpg = ROOT / "Lab_03/Task_03/images" / f"{name}.jpg"
        dest = ROOT / "Lab_03/Task_05/images" / f"{name}.jpg"
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(jpg.read_bytes())

    write(
        ROOT / "Lab_03/Task_03/index.html",
        f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>{NAME} — Profile</title>
</head>
<body>
  <nav>
    <a href="#about">About</a> |
    <a href="#education">Education</a> |
    <a href="#skills">Skills</a> |
    <a href="#contact">Contact</a> |
    <a href="hobbies.html">Hobbies</a>
  </nav>
  <h1>{NAME}</h1>
  <figure>
    <img src="images/profile.jpg" alt="Photo of {NAME}" width="200" height="200">
    <figcaption>{NAME} — BSCS · LGU · Roll {ROLL}</figcaption>
  </figure>
  <section id="about">
    <h2>About Me</h2>
    <p>I am learning to become a <strong>web developer</strong>. I <em>enjoy</em> building tidy pages.</p>
    <p>I study <abbr title="Bachelor of Science in Computer Science">BSCS</abbr> at
       <abbr title="Lahore Garrison University">LGU</abbr>. Highlight: <mark>CGPA focus</mark>.</p>
  </section>
  <section id="education">
    <h2>Education</h2>
    <ol>
      <li>Matric</li>
      <li>Intermediate</li>
      <li>BS Computer Science
        <ul>
          <li>Lahore Garrison University</li>
          <li>Web Development Technologies</li>
        </ul>
      </li>
    </ol>
  </section>
  <section id="skills">
    <h2>Skills</h2>
    <ul>
      <li>HTML<ul><li>Semantic tags</li><li>Lists</li></ul></li>
      <li>CSS<ul><li>Selectors</li></ul></li>
      <li>Teamwork</li>
    </ul>
  </section>
  <section id="courses">
    <h2>Courses</h2>
    <table border="1">
      <caption>Recent courses</caption>
      <tr><th>Course</th><th>Grade</th><th>Semester</th></tr>
      <tr><td>OOP</td><td>A</td><td>3</td></tr>
      <tr><td>Data Structures</td><td>B+</td><td>4</td></tr>
      <tr><td>Databases</td><td>A-</td><td>4</td></tr>
      <tr><td>Web Technologies</td><td>A</td><td>5</td></tr>
    </table>
  </section>
  <section id="contact">
    <h2>Contact</h2>
    <dl>
      <dt>Email</dt><dd><a href="mailto:laiba.butt@example.com">laiba.butt@example.com</a></dd>
      <dt>Phone</dt><dd><a href="tel:+923001112233">+92-300-1112233</a></dd>
      <dt>GitHub</dt><dd><a href="https://github.com/" target="_blank" rel="noopener">github.com</a></dd>
      <dt>Hobbies</dt><dd><a href="hobbies.html">hobbies.html</a></dd>
    </dl>
  </section>
  <p><a href="#">Back to top</a></p>
</body>
</html>""",
    )
    hobbies = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Hobbies — {NAME}</title>
</head>
<body>
  <p><a href="index.html">← Profile</a></p>
  <h1>Hobbies</h1>
  <h2>Sketching UI ideas</h2>
  <p>I sketch layout ideas before coding them.</p>
  <img src="images/hobby1.jpg" alt="Design hobby" width="320" height="200">
  <h2>Reading</h2>
  <p>Short articles about accessibility and HTML.</p>
  <img src="images/hobby2.jpg" alt="Reading hobby" width="320" height="200">
  <blockquote>“Make it work, make it right, make it fast.”</blockquote>
  <p><a href="index.html">Back to index.html</a></p>
</body>
</html>"""
    write(ROOT / "Lab_03/Task_03/hobbies.html", hobbies)
    write(
        ROOT / "Lab_03/Task_05/hobbies.html",
        hobbies.replace('href="index.html"', 'href="../Task_03/index.html"').replace(
            'src="images/', 'src="images/'
        ),
    )
    write(
        ROOT / "Lab_03/Task_04/all-links.html",
        f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>All Link Types — {NAME}</title>
</head>
<body>
  <h1>Contact Links</h1>
  <dl>
    <dt>Email</dt><dd><a href="mailto:laiba.butt@example.com">laiba.butt@example.com</a></dd>
    <dt>Telephone</dt><dd><a href="tel:+923001112233">+92-300-1112233</a></dd>
    <dt>Absolute (new tab)</dt><dd><a href="https://github.com/" target="_blank" rel="noopener">GitHub</a></dd>
    <dt>Relative</dt><dd><a href="../Task_05/hobbies.html">hobbies.html</a></dd>
  </dl>
  <p><a href="#">Back to top</a></p>
</body>
</html>""",
    )

    # Lab 04
    write(
        ROOT / "Lab_04/Task_01/news.html",
        f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>CS News — {NAME}</title>
</head>
<body>
  <header><h1>CS Department News</h1></header>
  <nav>
    <a href="../Task_03/index.html">Home</a> |
    <a href="../Task_04/faculty.html">Faculty</a> |
    <a href="../Task_05/programs.html">Programs</a> |
    <a href="../Task_06/contact.html">Contact</a>
  </nav>
  <main>
    <article>
      <h2>Workshop: Responsive Design</h2>
      <p><time datetime="2026-03-18">18 March 2026</time></p>
      <p>Hands-on session for juniors.</p>
    </article>
    <article>
      <h2>Lab Submission Reminder</h2>
      <p><time datetime="2026-03-22">22 March 2026</time></p>
      <p>Upload manuals 1–6 on Google Classroom.</p>
    </article>
    <aside><h3>Notice</h3><p>Bring laptops to the next lab.</p></aside>
  </main>
  <footer><p>&copy; 2026 CS · prepared by {NAME}</p></footer>
</body>
</html>""",
    )
    write(
        ROOT / "Lab_04/Task_02/schedule.html",
        f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Schedule — {NAME}</title>
</head>
<body>
  <h1>Exam Schedule</h1>
  <table border="1">
    <caption>Midterms</caption>
    <thead>
      <tr><th>Day</th><th>Course</th><th colspan="2">Session</th></tr>
    </thead>
    <tbody>
      <tr>
        <td rowspan="2">Monday</td>
        <td>Web Tech</td><td>AM</td><td>09:00</td>
      </tr>
      <tr><td>Databases</td><td>PM</td><td>14:00</td></tr>
      <tr><td>Tuesday</td><td>OS</td><td>AM</td><td>09:00</td></tr>
    </tbody>
  </table>
  <h2>Clip</h2>
  <video controls width="420"
    src="https://interactive-examples.mdn.mozilla.net/media/cc0-videos/flower.mp4">
  </video>
</body>
</html>""",
    )
    write(
        ROOT / "Lab_04/Task_03/index.html",
        f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>CS Home — {NAME}</title>
</head>
<body>
  <header>
    <h1>Department of Computer Science</h1>
    <p>Lahore Garrison University</p>
  </header>
  <nav>
    <a href="index.html">Home</a> |
    <a href="../Task_04/faculty.html">Faculty</a> |
    <a href="../Task_05/programs.html">Programs</a> |
    <a href="../Task_06/contact.html">Contact</a>
  </nav>
  <main>
    <section>
      <h2>Welcome</h2>
      <p>Practical computing programmes with strong lab focus.</p>
    </section>
    <article>
      <h3>Open Day</h3>
      <p><time datetime="2026-04-10">10 April 2026</time> — campus tours.</p>
    </article>
    <article>
      <h3>Seminar</h3>
      <p><time datetime="2026-04-15">15 April 2026</time> — career paths in web.</p>
    </article>
    <aside>
      <h3>Announcements</h3>
      <ul><li>Labs due soon</li><li>Library hours extended</li></ul>
    </aside>
  </main>
  <footer>
    <address>CS Dept · DHA Lahore · <a href="mailto:cs@lgu.edu.pk">cs@lgu.edu.pk</a></address>
    <p>&copy; 2026 LGU</p>
  </footer>
</body>
</html>""",
    )
    write(
        ROOT / "Lab_04/Task_04/faculty.html",
        f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Faculty — {NAME}</title>
</head>
<body>
  <header><h1>Faculty</h1></header>
  <nav>
    <a href="../Task_03/index.html">Home</a> |
    <a href="faculty.html">Faculty</a> |
    <a href="../Task_05/programs.html">Programs</a> |
    <a href="../Task_06/contact.html">Contact</a>
  </nav>
  <main>
    <table border="1">
      <caption>Faculty Members</caption>
      <thead><tr><th>Name</th><th>Role</th><th>Course</th></tr></thead>
      <tbody>
        <tr><td>Dr. Ali</td><td>Professor</td><td>AI</td></tr>
        <tr><td rowspan="2">Ms. Sara</td><td rowspan="2">Lecturer</td><td>Web</td></tr>
        <tr><td>HCI</td></tr>
        <tr><td>Mr. Hassan</td><td>Lecturer</td><td>DB</td></tr>
        <tr><td>Ms. Noor</td><td>Assistant Professor</td><td>Networks</td></tr>
        <tr><td>Dr. Farah</td><td>Associate Professor</td><td>OS</td></tr>
      </tbody>
      <tfoot><tr><td colspan="3">Five faculty profiles listed</td></tr></tfoot>
    </table>
    <h2>Lab Timetable</h2>
    <table border="1">
      <caption>Weekly labs</caption>
      <tr><th>Slot</th><th>Mon</th><th>Tue</th><th>Wed</th></tr>
      <tr>
        <td>09–11</td>
        <td rowspan="2">Lab set A</td>
        <td>Lab 03</td>
        <td>Lab 04</td>
      </tr>
      <tr>
        <td>11–13</td>
        <td colspan="2">Combined Lab 05–06</td>
      </tr>
    </table>
  </main>
</body>
</html>""",
    )
    write(
        ROOT / "Lab_04/Task_05/programs.html",
        f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Programs — {NAME}</title>
</head>
<body>
  <header><h1>Programs</h1></header>
  <nav>
    <a href="../Task_03/index.html">Home</a> |
    <a href="../Task_04/faculty.html">Faculty</a> |
    <a href="programs.html">Programs</a> |
    <a href="../Task_06/contact.html">Contact</a>
  </nav>
  <main>
    <section><h2>BSCS</h2><p>Core computer science degree.</p></section>
    <section><h2>BSSE</h2><p>Software engineering focus.</p></section>
    <section><h2>BSIT</h2><p>Information technology track.</p></section>
    <figure>
      <img src="https://images.unsplash.com/photo-1517694712202-14dd9538aa97?auto=format&amp;fit=crop&amp;w=480&amp;h=240&amp;q=80"
           alt="Students in a computer lab" width="480" height="240">
      <figcaption>Lab session at the department</figcaption>
    </figure>
    <iframe width="480" height="270" title="Intro video"
      src="https://www.youtube.com/embed/dQw4w9WgXcQ" allowfullscreen></iframe>
  </main>
</body>
</html>""",
    )
    write(
        ROOT / "Lab_04/Task_06/contact.html",
        f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Contact — {NAME}</title>
</head>
<body>
  <header><h1>Contact</h1></header>
  <nav>
    <a href="../Task_03/index.html">Home</a> |
    <a href="../Task_04/faculty.html">Faculty</a> |
    <a href="../Task_05/programs.html">Programs</a> |
    <a href="contact.html">Contact</a>
  </nav>
  <main>
    <address>
      Lahore Garrison University<br>
      Sector-C Phase-VI, DHA Lahore<br>
      <a href="tel:+924211111111">+92-42-111-111-111</a><br>
      <a href="mailto:cs@lgu.edu.pk">cs@lgu.edu.pk</a>
    </address>
    <h2>Map</h2>
    <iframe title="Campus map" width="560" height="300" style="border:0" loading="lazy"
      src="https://maps.google.com/maps?q=Lahore%20Garrison%20University&amp;output=embed"></iframe>
    <p>Pages checked for valid HTML5 structure by {NAME}.</p>
  </main>
</body>
</html>""",
    )

    # Lab 05
    write(
        ROOT / "Lab_05/Task_01/signup.html",
        f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Newsletter — {NAME}</title>
</head>
<body>
  <h1>Newsletter Sign-up</h1>
  <form action="../Task_06/thanks.html" method="get">
    <p><label for="name">Name:</label> <input id="name" name="name" required></p>
    <p><label for="email">Email:</label> <input type="email" id="email" name="email" required></p>
    <fieldset>
      <legend>Frequency</legend>
      <label><input type="radio" name="freq" value="daily"> Daily</label>
      <label><input type="radio" name="freq" value="weekly" checked> Weekly</label>
    </fieldset>
    <fieldset>
      <legend>Topics</legend>
      <label><input type="checkbox" name="topics" value="web"> Web</label>
      <label><input type="checkbox" name="topics" value="design"> Design</label>
    </fieldset>
    <p>
      <label for="city">City:</label>
      <select id="city" name="city">
        <option>Lahore</option><option>Karachi</option><option>Islamabad</option>
      </select>
    </p>
    <button type="submit">Join</button>
  </form>
</body>
</html>""",
    )
    write(
        ROOT / "Lab_05/Task_02/booking.html",
        f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Booking — {NAME}</title>
</head>
<body>
  <h1>Event Booking</h1>
  <form action="../Task_06/thanks.html" method="get">
    <fieldset>
      <legend>Details</legend>
      <p><label for="event-date">Date:</label>
         <input type="date" id="event-date" name="event-date" min="2026-10-25" required></p>
      <p><label for="seats">Seats (1–5):</label>
         <input type="number" id="seats" name="seats" min="1" max="5" required></p>
      <p><label for="phone">Phone 03XXXXXXXXX:</label>
         <input type="tel" id="phone" name="phone" pattern="03[0-9]{{9}}" required></p>
    </fieldset>
    <button type="submit">Book</button>
  </form>
</body>
</html>""",
    )
    write(
        ROOT / "Lab_05/Task_03/register.html",
        f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Registration — {NAME}</title>
</head>
<body>
  <h1>Student Registration</h1>
  <form action="../Task_06/thanks.html" method="get">
    <fieldset>
      <legend>Personal</legend>
      <p><label for="fullname">Full Name:</label><input id="fullname" name="fullname" required></p>
      <p><label for="father">Father Name:</label><input id="father" name="father" required></p>
      <p><label for="cnic">CNIC:</label>
         <input id="cnic" name="cnic" pattern="[0-9]{{5}}-[0-9]{{7}}-[0-9]" required></p>
      <p><label for="dob">DOB:</label><input type="date" id="dob" name="dob" required></p>
      <label><input type="radio" name="gender" value="F" required> Female</label>
      <label><input type="radio" name="gender" value="M"> Male</label>
      <p><label for="photo">Photo:</label><input type="file" id="photo" name="photo" accept="image/*"></p>
    </fieldset>
    <fieldset>
      <legend>Academic</legend>
      <p><label for="roll">Roll:</label>
         <input id="roll" name="roll" pattern="FA[0-9]{{2}}-BSCS-[0-9]{{3}}" placeholder="FA23-BSCS-001" required></p>
      <p><label for="program">Program:</label>
        <select id="program" name="program" required>
          <option value="">--Select--</option><option>BSCS</option><option>BSSE</option>
        </select></p>
      <p><label for="semester">Semester:</label>
         <input type="number" id="semester" name="semester" min="1" max="8" required></p>
      <label><input type="checkbox" name="courses" value="web"> Web</label>
      <label><input type="checkbox" name="courses" value="db"> DB</label>
    </fieldset>
    <fieldset>
      <legend>Contact</legend>
      <p><label for="email">Email:</label><input type="email" id="email" name="email" required></p>
      <p><label for="phone">Phone:</label>
         <input type="tel" id="phone" name="phone" pattern="03[0-9]{{9}}" required></p>
      <p><label for="address">Address:</label><textarea id="address" name="address" required></textarea></p>
      <label><input type="checkbox" name="terms" required> Agree to terms</label>
    </fieldset>
    <button type="submit">Submit</button>
    <button type="reset">Reset</button>
  </form>
</body>
</html>""",
    )
    write(
        ROOT / "Lab_05/Task_04/login.html",
        f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Login — {NAME}</title>
</head>
<body>
  <h1>Login</h1>
  <form action="../Task_06/thanks.html" method="post">
    <p><label for="user">Username:</label><input id="user" name="user" required></p>
    <p><label for="pwd">Password:</label><input type="password" id="pwd" name="pwd" minlength="8" required></p>
    <label><input type="checkbox" name="remember" value="1"> Remember me</label>
    <p><a href="#">Forgot password?</a></p>
    <button type="submit">Login</button>
  </form>
</body>
</html>""",
    )
    write(
        ROOT / "Lab_05/Task_05/feedback.html",
        f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Feedback — {NAME}</title>
</head>
<body>
  <h1>Feedback</h1>
  <form action="../Task_06/thanks.html" method="get">
    <input type="hidden" name="source" value="lab05">
    <p><label for="name">Name:</label><input id="name" name="name" required></p>
    <p><label for="email">Email:</label><input type="email" id="email" name="email" required></p>
    <p><label for="subject">Subject:</label>
      <select id="subject" name="subject"><option>Labs</option><option>General</option></select></p>
    <p><label for="rating">Rating:</label>
       <input type="range" id="rating" name="rating" min="1" max="10" value="7"></p>
    <p><label for="ctime">Contact time:</label><input type="time" id="ctime" name="ctime"></p>
    <p><label for="msg">Message:</label>
       <textarea id="msg" name="msg" maxlength="500" required></textarea></p>
    <button type="submit">Send</button>
  </form>
</body>
</html>""",
    )
    write(
        ROOT / "Lab_05/Task_06/thanks.html",
        f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Thanks — {NAME}</title>
</head>
<body>
  <h1>Thank you</h1>
  <p>Form received. Inspect the address bar (GET) or Network Payload (POST).</p>
  <pre id="q"></pre>
  <script>document.getElementById('q').textContent = location.search || '(POST body — no query)';</script>
</body>
</html>""",
    )

    # Lab 06
    write(
        ROOT / "Lab_06/Task_01/article.html",
        f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Why CSS? — {NAME}</title>
  <link rel="stylesheet" href="css/article.css">
</head>
<body>
  <article>
    <h1>Why Learn CSS?</h1>
    <span id="author">By {NAME}</span>
    <p>CSS shapes colour, type, spacing and layout across a site.</p>
    <p class="note">Tip: keep styles in one external file for reuse.</p>
  </article>
</body>
</html>""",
    )
    write(
        ROOT / "Lab_06/Task_01/css/article.css",
        """@import url("https://fonts.googleapis.com/css2?family=Nunito:wght@400;700&display=swap");
body {
  font-family: "Nunito", Calibri, sans-serif;
  background: #f0fdfa;
  margin: 0;
  padding: 2rem 1rem;
  color: #134e4a;
}
article {
  max-width: 520px;
  margin: 0 auto;
  background: #fff;
  border: 1px solid #99f6e4;
  padding: 1.5rem 1.75rem;
  border-radius: 12px;
}
h1 { color: #0f766e; margin: 0 0 0.35rem; }
#author { display: block; font-style: italic; color: #5eead4; margin-bottom: 1rem; color: #0d9488; }
.note {
  background: #ccfbf1;
  border-left: 5px solid #0f766e;
  padding: 0.75rem 1rem;
  margin: 0;
}""",
    )
    write(
        ROOT / "Lab_06/Task_02/selectors.html",
        f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Selectors — {NAME}</title>
  <link rel="stylesheet" href="selectors.css">
</head>
<body>
  <nav>
    <a href="#">Home</a>
    <a href="#">Courses</a>
    <a href="#">Contact</a>
  </nav>
  <table>
    <thead><tr><th>Course</th><th>Credit</th></tr></thead>
    <tbody>
      <tr><td>Web</td><td>3</td></tr>
      <tr><td>DB</td><td>3</td></tr>
      <tr><td>OS</td><td>3</td></tr>
    </tbody>
  </table>
  <input type="text" placeholder="Attribute selector">
  <p class="text" id="demo">BLUE wins — id beats class specificity.</p>
</body>
</html>""",
    )
    write(
        ROOT / "Lab_06/Task_02/selectors.css",
        """body { font-family: Calibri, Arial, sans-serif; margin: 1.5rem; max-width: 640px; }
nav { display: flex; background: #0f766e; }
nav a { flex: 1; text-align: center; color: #fff; text-decoration: none; padding: 0.7rem; }
nav a:hover { background: #f59e0b; }
table { border-collapse: collapse; width: 100%; margin: 1rem 0; }
th, td { border: 1px solid #99f6e4; padding: 8px; }
tr:nth-child(even) { background: #ccfbf1; }
input[type="text"] { border: 2px solid #0f766e; padding: 0.45rem; width: 100%; max-width: 300px; }
.text { color: #16a34a; }
#demo { color: blue; font-weight: 700; }""",
    )
    write(
        ROOT / "Lab_06/Task_03/three-methods.html",
        f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Three Methods — {NAME}</title>
  <link rel="stylesheet" href="external.css">
  <style>
    .internal {{ color: #64748b; font-weight: 700; }}
    #winner {{ color: green; }}
  </style>
</head>
<body>
  <h1>Three CSS Methods</h1>
  <p style="color: crimson; font-weight: 700;">1. Inline — crimson</p>
  <p class="internal">2. Internal — slate</p>
  <p class="external">3. External — teal</p>
  <p id="winner" class="external" style="color: purple;">
    Cascade check: inline purple beats internal/external.
  </p>
</body>
</html>""",
    )
    write(
        ROOT / "Lab_06/Task_03/external.css",
        """body { font-family: Calibri, Arial, sans-serif; margin: 1.5rem; background: #f8fafc; }
.external { color: #0f766e; font-weight: 700; }
#winner { color: navy; }""",
    )

    # Task 4 — copy profile + style
    import shutil

    t4 = ROOT / "Lab_06/Task_04"
    shutil.copy(ROOT / "Lab_03/Task_03/index.html", t4 / "index.html")
    shutil.copy(ROOT / "Lab_03/Task_03/hobbies.html", t4 / "hobbies.html")
    (t4 / "images").mkdir(exist_ok=True)
    for img in (ROOT / "Lab_03/Task_03/images").glob("*.jpg"):
        shutil.copy(img, t4 / "images" / img.name)
    for page in ("index.html", "hobbies.html"):
        p = t4 / page
        t = p.read_text()
        if "css/style.css" not in t:
            t = t.replace("</title>", '</title>\n  <link rel="stylesheet" href="css/style.css">', 1)
        p.write_text(t)
    write(
        ROOT / "Lab_06/Task_04/css/style.css",
        """@import url("https://fonts.googleapis.com/css2?family=Nunito:wght@400;700&display=swap");
body { font-family: "Nunito", Calibri, sans-serif; margin: 0; padding: 0 1.2rem 2rem; background: #f0fdfa; color: #134e4a; }
nav { background: #0f766e; margin: 0 -1.2rem 1rem; padding: 0.7rem 1rem; }
nav a { color: #ecfdf5; text-decoration: none; margin-right: 0.8rem; font-weight: 700; }
nav a:hover { color: #fde68a; }
nav a:visited { color: #99f6e4; }
h1 { background: #0f766e; color: #fff; padding: 1rem 1.2rem; margin: 0 -1.2rem 1rem; }
#about { border-left: 4px solid #0f766e; padding-left: 0.8rem; }
table { border-collapse: collapse; width: 100%; background: #fff; }
th, td { border: 1px solid #99f6e4; padding: 8px; }
tr:nth-child(even) { background: #ccfbf1; }
figure { background: #fff; padding: 1rem; border-radius: 10px; border: 1px solid #99f6e4; }
blockquote { border-left: 4px solid #f59e0b; background: #fffbeb; padding: 0.75rem 1rem; }""",
    )
    write(
        ROOT / "Lab_06/Task_05/dept/index.html",
        f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Styled Dept — {NAME}</title>
  <link rel="stylesheet" href="dept.css">
</head>
<body>
  <header><h1>Department of Computer Science</h1><p>Styled for Lab 06 · {NAME}</p></header>
  <nav><a href="#">Home</a><a href="#">Faculty</a><a href="#">Programs</a><a href="#">Contact</a></nav>
  <main>
    <section><h2>Welcome</h2><p>Teal theme applied via external CSS.</p></section>
    <table>
      <caption>Sample staff</caption>
      <tr><th>Name</th><th>Role</th></tr>
      <tr><td>Dr. Ali</td><td>Professor</td></tr>
      <tr><td>Ms. Sara</td><td>Lecturer</td></tr>
    </table>
  </main>
  <footer><p>&copy; 2026 CS</p></footer>
</body>
</html>""",
    )
    write(
        ROOT / "Lab_06/Task_05/dept/dept.css",
        """body { font-family: Calibri, Arial, sans-serif; margin: 0; background: #f8fafc; color: #134e4a; }
header { background: #0f766e; color: #fff; text-align: center; padding: 1.2rem; }
nav { display: flex; justify-content: center; gap: 1rem; background: #fff; padding: 0.7rem; border-bottom: 1px solid #99f6e4; }
nav a { color: #0f766e; font-weight: 700; text-decoration: none; }
nav a:hover { color: #b45309; }
main { max-width: 760px; margin: 1.2rem auto; padding: 0 1rem; }
table { border-collapse: collapse; width: 100%; background: #fff; }
th, td { border: 1px solid #99f6e4; padding: 8px; }
tr:nth-child(even) { background: #ccfbf1; }
footer { text-align: center; padding: 1rem; color: #64748b; }""",
    )
    write(
        ROOT / "Lab_06/Task_05/forms/register.html",
        f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Styled Form — {NAME}</title>
  <link rel="stylesheet" href="forms.css">
</head>
<body>
  <h1>Registration</h1>
  <form>
    <fieldset>
      <legend>Details</legend>
      <label for="name">Name</label>
      <input id="name" name="name">
      <label for="email">Email</label>
      <input type="email" id="email" name="email">
    </fieldset>
    <input type="submit" value="Register">
    <button type="reset">Clear</button>
  </form>
</body>
</html>""",
    )
    write(
        ROOT / "Lab_06/Task_05/forms/forms.css",
        """body { font-family: Calibri, Arial, sans-serif; max-width: 440px; margin: 2rem auto; background: #ecfdf5; }
h1 { color: #0f766e; text-align: center; }
form { background: #fff; padding: 1.2rem; border-radius: 10px; border: 1px solid #99f6e4; }
label { display: block; margin-top: 0.7rem; font-weight: 700; color: #0f766e; }
input { width: 100%; padding: 0.45rem; box-sizing: border-box; border: 1px solid #99f6e4; border-radius: 6px; }
input:focus { outline: 2px solid #0f766e; }
fieldset { border: 1px solid #5eead4; border-radius: 8px; }
legend { color: #0f766e; font-weight: 700; }
input[type="submit"], button { width: auto; margin-top: 0.8rem; margin-right: 0.4rem; padding: 0.5rem 1rem; border: 0; border-radius: 6px; font-weight: 700; }
input[type="submit"] { background: #0f766e; color: #fff; }
button { background: #e2e8f0; }""",
    )
    write(
        ROOT / "Lab_06/Task_06/specificity.html",
        f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Specificity — {NAME}</title>
  <style>
    .lead {{ color: green; }}
    p {{ color: red; }}
    #intro {{ color: blue; }}
    body {{ font-family: Calibri, Arial, sans-serif; margin: 1.5rem; }}
    table {{ border-collapse: collapse; }}
    th, td {{ border: 1px solid #94a3b8; padding: 8px; }}
  </style>
</head>
<body>
  <h1>Specificity Check</h1>
  <p id="intro" class="lead">Text</p>
  <table>
    <tr><th>Rule</th><th>Score</th><th>Colour</th></tr>
    <tr><td>p</td><td>0-0-1</td><td>red</td></tr>
    <tr><td>.lead</td><td>0-1-0</td><td>green</td></tr>
    <tr><td>#intro</td><td>1-0-0</td><td>blue (wins)</td></tr>
  </table>
  <p>Prediction by {NAME}: blue, because ID specificity is highest.</p>
</body>
</html>""",
    )
    print("scaffold complete")


if __name__ == "__main__":
    main()
