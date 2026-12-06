#!/usr/bin/env python3
"""Scaffold Labs 12–14 for Abdullah Imran (398)."""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1] / "labs" / "WebLab"
N, R = "Abdullah Imran", "398"


def w(p: Path, t: str) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(t.strip() + "\n", encoding="utf-8")
    print(p.relative_to(ROOT.parent.parent))


def lab12():
    w(ROOT / "Lab12/Task1/dom-basics.html", f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Lab 12 Task 1 — DOM Basics | {N}</title>
<style>
body{{font-family:Arial,sans-serif;padding:1.5rem;background:#f1f5f9}}
h1{{color:#1e3a8a}}
.highlight{{background:#fde68a;padding:.2rem .4rem;border-radius:4px}}
.hidden{{display:none}}
button{{margin:.25rem;padding:.5rem .9rem;background:#1e3a8a;color:#fff;border:0;border-radius:6px;cursor:pointer;font-weight:700}}
#box{{margin-top:1rem;padding:1rem;background:#fff;border:1px solid #cbd5e1;border-radius:8px}}
</style></head>
<body>
<h1 id="title">DOM Practice</h1>
<p id="info">Abdullah Imran · Roll 398 · click the buttons below.</p>
<button id="btnText">Change text</button>
<button id="btnHl">Toggle highlight</button>
<button id="btnHide">Hide / Show</button>
<div id="box"><p id="para">This paragraph can be hidden or highlighted.</p></div>
<script>
const title=document.querySelector('#title');
const para=document.querySelector('#para');
document.getElementById('btnText').addEventListener('click',()=>{{title.textContent='Title updated by DOM';}});
document.getElementById('btnHl').addEventListener('click',()=>{{title.classList.toggle('highlight');}});
document.getElementById('btnHide').addEventListener('click',()=>{{para.classList.toggle('hidden');}});
</script></body></html>""")

    w(ROOT / "Lab12/Task2/counter.html", f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Lab 12 Task 2 — Counter | {N}</title>
<style>
body{{font-family:Arial,sans-serif;padding:1.5rem;background:#eef2ff}}
.card{{max-width:480px;margin:0 auto;background:#fff;padding:1.25rem;border-radius:12px;border:1px solid #c7d2fe}}
h1{{color:#1e3a8a;font-size:1.2rem}}
textarea{{width:100%;min-height:90px;padding:.5rem;box-sizing:border-box}}
#count{{font-weight:700;color:#1e3a8a}}
button{{margin-top:.5rem;padding:.55rem 1rem;background:#1e3a8a;color:#fff;border:0;border-radius:6px;font-weight:700;cursor:pointer}}
ul{{margin-top:1rem;padding-left:1.2rem}}
</style></head>
<body>
<div class="card">
<h1>Live Character Counter</h1>
<p>{N} · {R}</p>
<form id="f">
<textarea id="msg" placeholder="Type a message..." maxlength="200"></textarea>
<p>Characters: <span id="count">0</span></p>
<button type="submit">Post message</button>
</form>
<ul id="list"></ul>
</div>
<script>
const msg=document.getElementById('msg');
const count=document.getElementById('count');
const list=document.getElementById('list');
msg.addEventListener('input',()=>{{count.textContent=msg.value.length;}});
document.getElementById('f').addEventListener('submit',e=>{{
  e.preventDefault();
  const text=msg.value.trim();
  if(!text) return;
  const li=document.createElement('li');
  li.textContent=text;
  list.appendChild(li);
  msg.value=''; count.textContent='0';
}});
</script></body></html>""")

    w(ROOT / "Lab12/Task3/profile-builder.html", f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Lab 12 Task 3 — Profile Builder | {N}</title>
<style>
body{{font-family:Arial,sans-serif;background:#f8fafc;padding:1rem;display:grid;grid-template-columns:1fr 1fr;gap:1rem}}
@media(max-width:800px){{body{{grid-template-columns:1fr}}}}
label{{display:block;margin-top:.5rem;font-weight:700;color:#1e3a8a}}
input,textarea{{width:100%;padding:.45rem;box-sizing:border-box}}
.preview,.saved{{background:#fff;border:1px solid #e2e8f0;border-radius:12px;padding:1rem}}
.card{{border-radius:12px;padding:1rem;color:#fff;min-height:160px}}
.warn{{color:#dc2626;font-weight:700}}
button{{margin-top:.75rem;padding:.55rem 1rem;background:#1e3a8a;color:#fff;border:0;border-radius:6px;font-weight:700;cursor:pointer}}
.saved-card{{margin:.5rem 0;padding:.75rem;border-radius:8px;color:#fff}}
</style></head>
<body>
<form id="builder">
<h2 style="color:#1e3a8a">Profile card builder · {N}</h2>
<label>Name</label><input id="name" value="Abdullah Imran">
<label>Designation</label><input id="role" value="BSCS Student">
<label>Bio (max 150)</label><textarea id="bio" maxlength="150">Building Lab 12 DOM skills.</textarea>
<p>Bio chars: <span id="bioCount">0</span></p>
<label>Theme colour</label><input id="color" type="color" value="#1e3a8a">
<label>Photo URL</label><input id="photo" value="https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=120&h=120&fit=crop">
<button type="submit">Save card</button>
</form>
<div>
<div class="preview"><h3>Live preview</h3><div id="card" class="card"></div></div>
<div class="saved" style="margin-top:1rem"><h3>Saved cards</h3><div id="saved"></div></div>
</div>
<script>
const els={{name:document.getElementById('name'),role:document.getElementById('role'),bio:document.getElementById('bio'),color:document.getElementById('color'),photo:document.getElementById('photo')}};
const card=document.getElementById('card'); const bioCount=document.getElementById('bioCount');
function render(){{
  const n=els.bio.value.length; bioCount.textContent=n; bioCount.className=n>130?'warn':'';
  card.style.background=els.color.value;
  card.innerHTML=`<img src="${{els.photo.value}}" alt="" width="72" height="72" style="border-radius:50%;object-fit:cover"><h3 style="margin:.5rem 0 0">${{els.name.value}}</h3><p>${{els.role.value}}</p><p style="opacity:.9;font-size:.9rem">${{els.bio.value}}</p>`;
}}
['input','change'].forEach(ev=>Object.values(els).forEach(el=>el.addEventListener(ev,render)));
render();
document.getElementById('builder').addEventListener('submit',e=>{{
  e.preventDefault();
  const div=document.createElement('div');
  div.className='saved-card'; div.style.background=els.color.value;
  div.textContent=`${{els.name.value}} — ${{els.role.value}}`;
  document.getElementById('saved').appendChild(div);
}});
</script></body></html>""")

    w(ROOT / "Lab12/Task4/todo.html", f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Lab 12 Task 4 — To-do | {N}</title>
<style>
body{{font-family:Arial,sans-serif;background:#f1f5f9;padding:1.5rem}}
.wrap{{max-width:480px;margin:0 auto;background:#fff;padding:1.25rem;border-radius:12px;border:1px solid #e2e8f0}}
h1{{color:#1e3a8a;font-size:1.25rem}}
input{{flex:1;padding:.5rem}} .row{{display:flex;gap:.5rem}}
button{{padding:.5rem .9rem;background:#1e3a8a;color:#fff;border:0;border-radius:6px;cursor:pointer;font-weight:700}}
li{{display:flex;justify-content:space-between;align-items:center;padding:.55rem 0;border-bottom:1px solid #e2e8f0;cursor:pointer}}
li.done span{{text-decoration:line-through;color:#64748b}}
.del{{background:#dc2626;padding:.25rem .5rem;font-size:.8rem}}
#stats{{margin-top:.75rem;font-weight:700;color:#1e3a8a}}
</style></head>
<body>
<div class="wrap">
<h1>To-do List</h1><p>{N} · {R}</p>
<div class="row"><input id="task" placeholder="New task"><button id="add">Add</button></div>
<ul id="list"></ul>
<p id="stats">0 of 0 tasks completed</p>
</div>
<script>
const list=document.getElementById('list'); const input=document.getElementById('task'); const stats=document.getElementById('stats');
function updateStats(){{
  const all=list.querySelectorAll('li').length; const done=list.querySelectorAll('li.done').length;
  stats.textContent=`${{done}} of ${{all}} tasks completed`;
}}
function addTask(){{
  const text=input.value.trim(); if(!text) return;
  const li=document.createElement('li');
  li.innerHTML=`<span>${{text}}</span><button class="del" type="button">✕</button>`;
  list.appendChild(li); input.value=''; updateStats();
}}
document.getElementById('add').addEventListener('click',addTask);
input.addEventListener('keydown',e=>{{ if(e.key==='Enter') addTask(); }});
list.addEventListener('click',e=>{{
  if(e.target.classList.contains('del')){{ e.target.parentElement.remove(); updateStats(); }}
  else if(e.target.tagName==='LI'||e.target.tagName==='SPAN'){{
    (e.target.closest('li')).classList.toggle('done'); updateStats();
  }}
}});
</script></body></html>""")

    w(ROOT / "Lab12/Task5/events.html", f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Lab 12 Task 5 — Mouse/Keyboard | {N}</title>
<style>
body{{font-family:Arial,sans-serif;padding:1.25rem;background:#0f172a;color:#e2e8f0}}
.box{{width:220px;height:120px;background:#1e3a8a;border-radius:10px;display:flex;align-items:center;justify-content:center;margin-bottom:1rem}}
.thumbs{{display:flex;gap:8px;margin:.5rem 0}}
.thumbs img{{width:72px;height:50px;object-fit:cover;cursor:pointer;border-radius:4px;border:2px solid transparent}}
.thumbs img.active{{border-color:#fbbf24}}
#large{{width:320px;height:200px;object-fit:cover;border-radius:8px;transition:transform .2s}}
#large.zoom{{transform:scale(1.25)}}
section{{margin-bottom:1.5rem;background:#1e293b;padding:1rem;border-radius:10px}}
</style></head>
<body>
<h1 style="color:#93c5fd">Mouse &amp; Keyboard · {N}</h1>
<section>
<h2>A · Hover box</h2>
<div class="box" id="box">Move mouse here</div>
<p id="coords">x: —, y: —</p>
</section>
<section>
<h2>B · Gallery</h2>
<div class="thumbs">
<img class="active" src="images/t1.jpg" data-full="images/t1.jpg" alt="1">
<img src="images/t2.jpg" data-full="images/t2.jpg" alt="2">
<img src="images/t3.jpg" data-full="images/t3.jpg" alt="3">
<img src="images/t4.jpg" data-full="images/t4.jpg" alt="4">
</div>
<img id="large" src="images/t1.jpg" alt="Large">
</section>
<section>
<h2>C · Keyboard</h2>
<p>Last key: <strong id="key">—</strong> · Presses: <strong id="kc">0</strong></p>
</section>
<script>
const box=document.getElementById('box');
box.addEventListener('mouseover',()=>box.style.background='#0f766e');
box.addEventListener('mouseout',()=>box.style.background='#1e3a8a');
box.addEventListener('mousemove',e=>{{document.getElementById('coords').textContent=`x: ${{e.clientX}}, y: ${{e.clientY}}`;}});
const large=document.getElementById('large');
document.querySelector('.thumbs').addEventListener('click',e=>{{
  if(e.target.tagName!=='IMG') return;
  document.querySelectorAll('.thumbs img').forEach(i=>i.classList.remove('active'));
  e.target.classList.add('active'); large.src=e.target.dataset.full;
}});
large.addEventListener('dblclick',()=>large.classList.toggle('zoom'));
let kc=0;
document.addEventListener('keydown',e=>{{
  document.getElementById('key').textContent=e.key;
  document.getElementById('kc').textContent=++kc;
}});
</script></body></html>""")

    w(ROOT / "Lab12/Task6/menu.html", f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Lab 12 Task 6 — JS Menu | {N}</title>
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{font-family:Arial,sans-serif;background:#f8fafc}}
nav{{background:#1e3a8a;color:#fff;padding:12px 16px;display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap}}
.logo{{font-weight:700}}
#toggle{{display:none;background:transparent;border:1px solid #fff;color:#fff;padding:.35rem .6rem;border-radius:6px;cursor:pointer;font-size:1.2rem}}
.links{{display:flex;gap:16px;list-style:none}}
.links a{{color:#e0e7ff;text-decoration:none;font-weight:600}}
main{{padding:1.5rem}}
@media(max-width:768px){{
  #toggle{{display:block}}
  .links{{display:none;flex-direction:column;width:100%;margin-top:.75rem}}
  .links.open{{display:flex}}
}}
</style></head>
<body>
<nav>
<span class="logo">CS@LGU</span>
<button id="toggle" type="button" aria-label="Menu">&#9776;</button>
<ul class="links" id="links">
<li><a href="#">Home</a></li><li><a href="#">Courses</a></li><li><a href="#">Contact</a></li>
</ul>
</nav>
<main><h1 style="color:#1e3a8a">JS Hamburger Menu</h1><p>{N} · {R} · classList.toggle (no checkbox)</p></main>
<script>
const links=document.getElementById('links');
document.getElementById('toggle').addEventListener('click',()=>links.classList.toggle('open'));
links.querySelectorAll('a').forEach(a=>a.addEventListener('click',()=>links.classList.remove('open')));
</script></body></html>""")


def lab13():
    w(ROOT / "Lab13/Task1/validate.html", f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Lab 13 Task 1 — Regex Validation | {N}</title>
<style>
body{{font-family:Arial,sans-serif;background:#eef2ff;display:flex;justify-content:center;padding:2rem}}
form{{background:#fff;padding:1.25rem;border-radius:12px;width:min(380px,100%);border:1px solid #c7d2fe}}
h1{{color:#1e3a8a;font-size:1.15rem}}
label{{display:block;margin-top:.6rem;font-weight:700}}
input{{width:100%;padding:.5rem;box-sizing:border-box}}
input.invalid{{border:2px solid #dc2626}} input.valid{{border:2px solid #16a34a}}
.error{{color:#dc2626;font-size:.85rem;min-height:1.1em;display:block}}
button{{margin-top:1rem;width:100%;padding:.6rem;background:#1e3a8a;color:#fff;border:0;border-radius:8px;font-weight:700;cursor:pointer}}
#ok{{color:#0f766e;font-weight:700;margin-top:.75rem}}
</style></head>
<body>
<form id="f" novalidate>
<h1>Email &amp; Phone Check</h1><p>{N} · {R}</p>
<label for="email">Email</label>
<input id="email" name="email">
<small class="error" id="emailErr"></small>
<label for="phone">Phone (03XXXXXXXXX)</label>
<input id="phone" name="phone">
<small class="error" id="phoneErr"></small>
<button>Validate</button>
<p id="ok"></p>
</form>
<script>
const emailRe=/^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/; const phoneRe=/^03[0-9]{{9}}$/;
function show(id,msg){{document.getElementById(id+'Err').textContent=msg; document.getElementById(id).classList.add('invalid'); document.getElementById(id).classList.remove('valid');}}
function clear(id){{document.getElementById(id+'Err').textContent=''; document.getElementById(id).classList.remove('invalid'); document.getElementById(id).classList.add('valid');}}
document.getElementById('f').addEventListener('submit',e=>{{
  e.preventDefault(); let valid=true; document.getElementById('ok').textContent='';
  const email=document.getElementById('email').value.trim();
  const phone=document.getElementById('phone').value.trim();
  if(!emailRe.test(email)){{show('email','Enter a valid email address'); valid=false;}} else clear('email');
  if(!phoneRe.test(phone)){{show('phone','Phone must match 03XXXXXXXXX'); valid=false;}} else clear('phone');
  if(valid) document.getElementById('ok').textContent='Both fields are valid ✓';
}});
</script></body></html>""")

    w(ROOT / "Lab13/Task2/notes.html", f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Lab 13 Task 2 — Notes | {N}</title>
<style>
body{{font-family:Arial,sans-serif;background:#f8fafc;padding:1.5rem}}
.card{{max-width:480px;margin:0 auto;background:#fff;padding:1.25rem;border-radius:12px;border:1px solid #e2e8f0}}
h1{{color:#1e3a8a;font-size:1.2rem}}
input{{width:70%;padding:.5rem}} button{{padding:.5rem .8rem;margin-left:.35rem;background:#1e3a8a;color:#fff;border:0;border-radius:6px;cursor:pointer;font-weight:700}}
#clear{{background:#dc2626}}
li{{padding:.4rem 0;border-bottom:1px solid #e2e8f0}}
#dump{{margin-top:1rem;background:#0f172a;color:#86efac;padding:.75rem;border-radius:8px;font:12px monospace;white-space:pre-wrap}}
</style></head>
<body>
<div class="card">
<h1>Notes (localStorage)</h1><p>{N} · {R}</p>
<input id="note" placeholder="Write a note"><button id="add">Save</button><button id="clear">Clear all</button>
<ul id="list"></ul>
<pre id="dump"></pre>
</div>
<script>
const KEY='notes';
function load(){{ return JSON.parse(localStorage.getItem(KEY)||'[]'); }}
function save(arr){{ localStorage.setItem(KEY, JSON.stringify(arr)); render(); }}
function render(){{
  const arr=load();
  document.getElementById('list').innerHTML=arr.map(n=>`<li>${{n}}</li>`).join('');
  document.getElementById('dump').textContent='Application > Local Storage\\nKey: notes\\nValue: '+JSON.stringify(arr);
}}
document.getElementById('add').addEventListener('click',()=>{{
  const t=document.getElementById('note').value.trim(); if(!t) return;
  const arr=load(); arr.push(t); save(arr); document.getElementById('note').value='';
}});
document.getElementById('clear').addEventListener('click',()=>{{ localStorage.removeItem(KEY); render(); }});
if(!localStorage.getItem(KEY)) save(['Revise regular expressions','Submit Lab 13 on GCR']);
else render();
</script></body></html>""")

    # Shared auth CSS/JS for tasks 3-6
    w(ROOT / "Lab13/Task3/register.html", f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Register | {N}</title>
<style>
body{{font-family:Arial,sans-serif;background:#eef2ff;padding:1rem}}
form{{max-width:440px;margin:0 auto;background:#fff;padding:1.25rem;border-radius:12px;border:1px solid #c7d2fe}}
h1{{color:#1e3a8a;font-size:1.2rem}} label{{display:block;margin-top:.55rem;font-weight:700;color:#1e3a8a}}
input,select{{width:100%;padding:.45rem;box-sizing:border-box}}
input.invalid{{border:2px solid #dc2626}} input.valid{{border:2px solid #16a34a}}
.error{{color:#dc2626;font-size:.8rem;display:block;min-height:1em}}
#meter{{height:8px;background:#e2e8f0;border-radius:4px;margin-top:.35rem;overflow:hidden}}
#meter>div{{height:100%;width:0;background:#dc2626;transition:width .2s}}
button{{margin-top:1rem;width:100%;padding:.65rem;background:#1e3a8a;color:#fff;border:0;border-radius:8px;font-weight:700;cursor:pointer}}
#msg{{margin-top:.75rem;font-weight:700;color:#0f766e}}
</style></head>
<body>
<form id="regForm" novalidate>
<h1>Registration · {N}</h1>
<label>Full name</label><input id="fullname"><small class="error" id="fullnameErr"></small>
<label>Email</label><input id="email" type="email"><small class="error" id="emailErr"></small>
<label>Phone</label><input id="phone" placeholder="03XXXXXXXXX"><small class="error" id="phoneErr"></small>
<label>CNIC</label><input id="cnic" placeholder="#####-#######-#"><small class="error" id="cnicErr"></small>
<label>Password</label><input id="password" type="password"><div id="meter"><div id="bar"></div></div><small id="strength"></small><small class="error" id="passwordErr"></small>
<label>Confirm password</label><input id="confirm" type="password"><small class="error" id="confirmErr"></small>
<label>Program</label><select id="program"><option value="">--Select--</option><option>BSCS</option><option>BSSE</option><option>BSIT</option></select><small class="error" id="programErr"></small>
<label>Gender</label>
<label style="font-weight:400"><input type="radio" name="gender" value="M"> Male</label>
<label style="font-weight:400"><input type="radio" name="gender" value="F"> Female</label>
<small class="error" id="genderErr"></small>
<label style="font-weight:400"><input type="checkbox" id="terms"> I agree to terms</label><small class="error" id="termsErr"></small>
<button>Register</button>
<p id="msg"></p>
<p><a href="../Task5/login.html">Already have an account? Login</a></p>
</form>
<script src="../Task4/auth.js"></script>
<script>
const re={{name:/^[A-Za-z ]{{3,40}}$/,email:/^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/,phone:/^03[0-9]{{9}}$/,cnic:/^[0-9]{{5}}-[0-9]{{7}}-[0-9]$/,pass:/^(?=.*[a-z])(?=.*[A-Z])(?=.*\\d)(?=.*[^A-Za-z0-9]).{{8,}}$/}};
function show(id,msg){{document.getElementById(id+'Err').textContent=msg; const el=document.getElementById(id); if(el){{el.classList.add('invalid');el.classList.remove('valid');}}}}
function clear(id){{document.getElementById(id+'Err').textContent=''; const el=document.getElementById(id); if(el){{el.classList.remove('invalid');el.classList.add('valid');}}}}
function strength(p){{
  let s=0; if(p.length>=8)s++; if(/[A-Z]/.test(p))s++; if(/[a-z]/.test(p))s++; if(/\\d/.test(p))s++; if(/[^A-Za-z0-9]/.test(p))s++;
  const labels=['','Weak','Weak','Medium','Strong','Strong']; const colors=['','#dc2626','#dc2626','#f59e0b','#16a34a','#16a34a'];
  document.getElementById('bar').style.width=(s*20)+'%'; document.getElementById('bar').style.background=colors[s]||'#dc2626';
  document.getElementById('strength').textContent=labels[s]||'';
}}
document.getElementById('password').addEventListener('input',e=>strength(e.target.value));
['fullname','email','phone','cnic','password','confirm'].forEach(id=>document.getElementById(id).addEventListener('input',()=>validateField(id)));
function validateField(id){{
  const v=document.getElementById(id).value.trim();
  if(id==='fullname') return re.name.test(v)?(clear(id),true):(show(id,'Letters/spaces, 3-40 chars'),false);
  if(id==='email'){{
    if(!re.email.test(v)){{show(id,'Enter a valid email');return false;}}
    if(getUsers().some(u=>u.email===v)){{show(id,'Email already registered');return false;}}
    clear(id); return true;
  }}
  if(id==='phone') return re.phone.test(v)?(clear(id),true):(show(id,'Use 03XXXXXXXXX'),false);
  if(id==='cnic') return re.cnic.test(v)?(clear(id),true):(show(id,'Format #####-#######-#'),false);
  if(id==='password') return re.pass.test(v)?(clear(id),true):(show(id,'8+ with upper, lower, digit, symbol'),false);
  if(id==='confirm') return v===document.getElementById('password').value?(clear(id),true):(show(id,'Passwords must match'),false);
}}
document.getElementById('regForm').addEventListener('submit',e=>{{
  e.preventDefault();
  let ok=true;
  ['fullname','email','phone','cnic','password','confirm'].forEach(id=>{{ if(!validateField(id)) ok=false; }});
  if(!document.getElementById('program').value){{document.getElementById('programErr').textContent='Select a program'; ok=false;}} else document.getElementById('programErr').textContent='';
  if(!document.querySelector('input[name=gender]:checked')){{document.getElementById('genderErr').textContent='Select gender'; ok=false;}} else document.getElementById('genderErr').textContent='';
  if(!document.getElementById('terms').checked){{document.getElementById('termsErr').textContent='Accept terms'; ok=false;}} else document.getElementById('termsErr').textContent='';
  if(!ok) return;
  const user={{fullname:document.getElementById('fullname').value.trim(),email:document.getElementById('email').value.trim(),phone:document.getElementById('phone').value.trim(),cnic:document.getElementById('cnic').value.trim(),password:document.getElementById('password').value,program:document.getElementById('program').value,gender:document.querySelector('input[name=gender]:checked').value}};
  const users=getUsers(); users.push(user); localStorage.setItem('users', JSON.stringify(users));
  document.getElementById('msg').textContent='Registered! Redirecting to login…';
  setTimeout(()=>location.href='../Task5/login.html',2000);
}});
</script></body></html>""")

    w(ROOT / "Lab13/Task4/auth.js", """function getUsers(){ return JSON.parse(localStorage.getItem('users')||'[]'); }
function setUsers(u){ localStorage.setItem('users', JSON.stringify(u)); }
""")

    w(ROOT / "Lab13/Task4/storage-demo.html", f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Lab 13 Task 4 — Users Storage | {N}</title>
<style>body{{font-family:Arial,sans-serif;padding:1.5rem;background:#0f172a;color:#e2e8f0}} pre{{background:#020617;padding:1rem;border-radius:8px;white-space:pre-wrap}}</style>
</head><body>
<h1>localStorage users</h1><p>{N} · {R}</p>
<pre id="out"></pre>
<p><a style="color:#93c5fd" href="../Task3/register.html">Go register</a> · <a style="color:#93c5fd" href="../Task5/login.html">Login</a></p>
<script src="auth.js"></script>
<script>
if(!getUsers().length){{
  setUsers([{{fullname:'{N}',email:'abdullah@example.com',phone:'03001234567',cnic:'35202-1234567-1',password:'Abcd@1234',program:'BSCS',gender:'M'}}]);
}}
document.getElementById('out').textContent='Application > Local Storage\\nKey: users\\nValue: '+JSON.stringify(getUsers(),null,2);
</script></body></html>""")

    w(ROOT / "Lab13/Task5/login.html", f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Login | {N}</title>
<style>
body{{font-family:Arial,sans-serif;background:#eef2ff;display:flex;justify-content:center;padding:2rem}}
form{{background:#fff;padding:1.25rem;border-radius:12px;width:min(360px,100%);border:1px solid #c7d2fe}}
h1{{color:#1e3a8a}} input{{width:100%;padding:.5rem;box-sizing:border-box;margin:.35rem 0}}
button{{width:100%;padding:.6rem;background:#1e3a8a;color:#fff;border:0;border-radius:8px;font-weight:700;cursor:pointer;margin-top:.5rem}}
.err{{color:#dc2626;font-weight:700;min-height:1.2em}}
</style></head>
<body>
<form id="login">
<h1>Login</h1><p>{N} · {R}</p>
<input id="email" type="email" placeholder="Email">
<input id="password" type="password" placeholder="Password">
<label><input type="checkbox" id="show"> Show password</label>
<button>Login</button>
<p class="err" id="err"></p>
<p><a href="../Task3/register.html">Create account</a></p>
</form>
<script src="../Task4/auth.js"></script>
<script>
document.getElementById('show').addEventListener('change',e=>{{
  document.getElementById('password').type=e.target.checked?'text':'password';
}});
document.getElementById('login').addEventListener('submit',e=>{{
  e.preventDefault();
  const email=document.getElementById('email').value.trim();
  const password=document.getElementById('password').value;
  const user=getUsers().find(u=>u.email===email && u.password===password);
  if(!user){{ document.getElementById('err').textContent='Invalid email or password'; return; }}
  sessionStorage.setItem('currentUser', JSON.stringify({{email:user.email,fullname:user.fullname,program:user.program,phone:user.phone}}));
  location.href='dashboard.html';
}});
</script></body></html>""")

    w(ROOT / "Lab13/Task5/dashboard.html", f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Dashboard | {N}</title>
<style>
:root{{--bg:#f8fafc;--fg:#0f172a;--card:#fff;--acc:#1e3a8a}}
body.dark{{--bg:#0f172a;--fg:#e2e8f0;--card:#1e293b;--acc:#60a5fa}}
body{{font-family:Arial,sans-serif;background:var(--bg);color:var(--fg);padding:1.25rem;transition:.2s}}
.card{{background:var(--card);padding:1.25rem;border-radius:12px;max-width:720px;margin:0 auto}}
button{{margin:.25rem .35rem .25rem 0;padding:.5rem .9rem;background:var(--acc);color:#fff;border:0;border-radius:6px;cursor:pointer;font-weight:700}}
table{{width:100%;border-collapse:collapse;margin-top:1rem}} th,td{{border:1px solid #cbd5e1;padding:8px;text-align:left}}
th{{background:var(--acc);color:#fff}}
</style></head>
<body>
<div class="card">
<h1 id="greet">Dashboard</h1>
<p id="details"></p>
<button id="theme">Toggle dark mode</button>
<button id="logout">Logout</button>
<button id="del" style="background:#dc2626">Delete my account</button>
<h2>Registered users</h2>
<table><thead><tr><th>Name</th><th>Email</th><th>Program</th><th>Phone</th></tr></thead><tbody id="tbody"></tbody></table>
</div>
<script src="../Task4/auth.js"></script>
<script>
const cur=JSON.parse(sessionStorage.getItem('currentUser')||'null');
if(!cur) location.href='login.html';
document.getElementById('greet').textContent=`Welcome, ${{cur.fullname}}`;
document.getElementById('details').textContent=`Email: ${{cur.email}} · Program: ${{cur.program}} · Phone: ${{cur.phone}}`;
function renderUsers(){{
  document.getElementById('tbody').innerHTML=getUsers().map(u=>`<tr><td>${{u.fullname}}</td><td>${{u.email}}</td><td>${{u.program}}</td><td>${{u.phone}}</td></tr>`).join('');
}}
renderUsers();
if(localStorage.getItem('theme')==='dark') document.body.classList.add('dark');
document.getElementById('theme').addEventListener('click',()=>{{
  document.body.classList.toggle('dark');
  localStorage.setItem('theme', document.body.classList.contains('dark')?'dark':'light');
}});
document.getElementById('logout').addEventListener('click',()=>{{ sessionStorage.removeItem('currentUser'); location.href='login.html'; }});
document.getElementById('del').addEventListener('click',()=>{{
  setUsers(getUsers().filter(u=>u.email!==cur.email));
  sessionStorage.removeItem('currentUser');
  alert('Account deleted'); location.href='../Task3/register.html';
}});
</script></body></html>""")

    # Task6 is covered in dashboard (theme + delete) - add pointer page
    w(ROOT / "Lab13/Task6/README.txt", f"""Lab 13 Task 6 — Remember preferences
Implemented on dashboard.html (Task5):
- Dark-mode toggle persisted in localStorage key 'theme'
- Delete my account removes user from users array
Student: {N} · {R}
""")


def lab14():
    # Task1 app.js
    w(ROOT / "Lab14/Task1/package.json", json.dumps({"name": "lab14-task1-abdullah", "version": "1.0.0", "main": "app.js", "dependencies": {"express": "^4.21.0"}}, indent=2))
    w(ROOT / "Lab14/Task1/app.js", f"""const express = require("express");
const app = express();
const PORT = 3001;
app.get("/", (req, res) => res.send("<h1>Lab 14 Task 1 — {N}</h1><p><a href='/greet?name=Ali'>/greet?name=Ali</a> · <a href='/square/7'>/square/7</a></p>"));
app.get("/greet", (req, res) => {{
  const name = req.query.name || "Guest";
  res.send(`<h1>Hello, ${{name}}!</h1><p>Query string demo · Roll {R}</p>`);
}});
app.get("/square/:n", (req, res) => {{
  const n = Number(req.params.n);
  res.send(`<h1>${{n}}² = ${{n * n}}</h1>`);
}});
app.listen(PORT, () => console.log(`Server running at http://localhost:${{PORT}}`));
""")

    # Task2 contact
    w(ROOT / "Lab14/Task2/package.json", json.dumps({"name": "lab14-task2-abdullah", "version": "1.0.0", "main": "server.js", "dependencies": {"express": "^4.21.0"}}, indent=2))
    w(ROOT / "Lab14/Task2/public/contact.html", f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Contact | {N}</title>
<style>body{{font-family:Arial,sans-serif;padding:1.5rem;background:#eef2ff}} form{{max-width:400px;background:#fff;padding:1.25rem;border-radius:12px}}
input,textarea{{width:100%;padding:.5rem;margin:.35rem 0;box-sizing:border-box}} button{{padding:.55rem 1rem;background:#1e3a8a;color:#fff;border:0;border-radius:6px;font-weight:700}}</style>
</head><body>
<h1>Contact Form</h1><p>{N} · {R}</p>
<form action="/contact" method="POST">
<input name="name" placeholder="Your name">
<textarea name="message" rows="4" placeholder="Message"></textarea>
<button>Send</button>
</form></body></html>""")
    w(ROOT / "Lab14/Task2/server.js", f"""const express = require("express");
const app = express();
const PORT = 3002;
app.use(express.static("public"));
app.use(express.urlencoded({{ extended: true }}));
app.post("/contact", (req, res) => {{
  const {{ name, message }} = req.body;
  console.log(`New message from ${{name || "(empty)"}}`);
  if (!name || !message) {{
    return res.status(400).send("<h1>400 Invalid data</h1><p>Name and message required. <a href='/contact.html'>Go back</a></p>");
  }}
  res.send(`<h1>Thank you, ${{name}}!</h1><p>We received: ${{message}}</p><p>{N} Lab 14 Task 2</p>`);
}});
app.listen(PORT, () => console.log(`Open http://localhost:${{PORT}}/contact.html`));
""")

    # Task3-5 combined registration server (use one server for Task4/5/6)
    w(ROOT / "Lab14/Task3/package.json", json.dumps({"name": "lab14-setup-abdullah", "version": "1.0.0", "main": "server.js", "dependencies": {"express": "^4.21.0"}}, indent=2))
    w(ROOT / "Lab14/Task3/public/index.html", f"""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>Lab14 Home | {N}</title>
<style>body{{font-family:Arial,sans-serif;padding:2rem;background:#f1f5f9}} a{{color:#1e3a8a;font-weight:700}}</style>
</head><body><h1>Lab 14 · {N} ({R})</h1><p><a href="/about">About</a></p></body></html>""")
    w(ROOT / "Lab14/Task3/server.js", f"""const express=require("express"); const app=express(); const PORT=3003;
app.use(express.static("public"));
app.get("/about",(req,res)=>res.send("<h1>About</h1><p>Node + Express setup by {N}</p>"));
app.listen(PORT,()=>console.log(`Server running at http://localhost:${{PORT}}`));
""")

    # Task4+5 main registration server
    w(ROOT / "Lab14/Task4/package.json", json.dumps({"name": "lab14-register-abdullah", "version": "1.0.0", "main": "server.js", "dependencies": {"express": "^4.21.0"}}, indent=2))
    w(ROOT / "Lab14/Task4/data/students.json", "[]")
    w(ROOT / "Lab14/Task4/public/index.html", f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Register Server | {N}</title>
<style>body{{font-family:Arial,sans-serif;background:#eef2ff;padding:1.5rem}} form{{max-width:420px;background:#fff;padding:1.25rem;border-radius:12px}}
label{{display:block;margin-top:.5rem;font-weight:700;color:#1e3a8a}} input,select{{width:100%;padding:.45rem;box-sizing:border-box}}
button{{margin-top:1rem;padding:.6rem 1rem;background:#1e3a8a;color:#fff;border:0;border-radius:8px;font-weight:700;cursor:pointer}}</style>
</head><body>
<h1>Server Registration</h1><p>{N} · {R}</p>
<form action="/register" method="POST">
<label>Name</label><input name="name">
<label>Email</label><input name="email" type="email">
<label>Phone</label><input name="phone" placeholder="03XXXXXXXXX">
<label>Program</label><select name="program"><option>BSCS</option><option>BSSE</option><option>BSIT</option></select>
<label>Semester</label><input name="semester" type="number" min="1" max="8" value="5">
<button>Submit</button>
</form>
<p><a href="/students">View students</a> · <a href="/search?program=BSCS">Search BSCS</a></p>
</body></html>""")
    w(ROOT / "Lab14/Task4/server.js", f"""const express = require("express");
const fs = require("fs");
const path = require("path");
const app = express();
const PORT = 3004;
const FILE = path.join(__dirname, "data", "students.json");
app.use(express.static("public"));
app.use(express.urlencoded({{ extended: true }}));
app.use((req, res, next) => {{ console.log(req.method, req.url); next(); }});

const escapeHtml = (s="") => String(s).replace(/[&<>"']/g, c => ({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}})[c]);
const readAll = () => fs.existsSync(FILE) ? JSON.parse(fs.readFileSync(FILE, "utf8")) : [];
const writeAll = list => fs.writeFileSync(FILE, JSON.stringify(list, null, 2));

app.post("/register", (req, res) => {{
  const {{ name, email, phone, program, semester }} = req.body;
  const errors = [];
  if (!name || !name.trim()) errors.push("Name is required");
  if (!email || !email.includes("@")) errors.push("Valid email is required");
  if (!/^03[0-9]{{9}}$/.test(phone || "")) errors.push("Phone must be 03XXXXXXXXX");
  const sem = Number(semester);
  if (!sem || sem < 1 || sem > 8) errors.push("Semester must be 1-8");
  if (errors.length) {{
    return res.status(400).send(`<h1>400 Bad Request</h1><ul>${{errors.map(e=>`<li>${{escapeHtml(e)}}</li>`).join("")}}</ul><a href="/">Go back</a>`);
  }}
  const record = {{ id: Date.now(), name: name.trim(), email, phone, program, semester: sem, createdAt: new Date().toISOString() }};
  const all = readAll(); all.push(record); writeAll(all);
  res.send(`<h1>Registered</h1><table border="1" cellpadding="6"><tr><th>Field</th><th>Value</th></tr>
  <tr><td>ID</td><td>${{record.id}}</td></tr><tr><td>Name</td><td>${{escapeHtml(record.name)}}</td></tr>
  <tr><td>Email</td><td>${{escapeHtml(record.email)}}</td></tr><tr><td>Phone</td><td>${{escapeHtml(record.phone)}}</td></tr>
  <tr><td>Program</td><td>${{escapeHtml(record.program)}}</td></tr><tr><td>Semester</td><td>${{record.semester}}</td></tr></table>
  <p><a href="/students">All students</a></p>`);
}});

app.get("/students", (req, res) => {{
  const all = readAll();
  const rows = all.map(s => `<tr><td><a href="/students/${{s.id}}">${{s.id}}</a></td><td>${{escapeHtml(s.name)}}</td><td>${{escapeHtml(s.email)}}</td><td>${{escapeHtml(s.program)}}</td><td>${{s.semester}}</td></tr>`).join("");
  res.send(`<h1>Students (${{all.length}})</h1><table border="1" cellpadding="6"><tr><th>ID</th><th>Name</th><th>Email</th><th>Program</th><th>Sem</th></tr>${{rows}}</table><p><a href="/">Home</a></p>`);
}});

app.get("/students/:id", (req, res) => {{
  const s = readAll().find(x => String(x.id) === req.params.id);
  if (!s) return res.status(404).send("<h1>404 Not Found</h1>");
  res.send(`<h1>Student ${{s.id}}</h1><pre>${{escapeHtml(JSON.stringify(s, null, 2))}}</pre><a href="/students">Back</a>`);
}});

app.get("/search", (req, res) => {{
  const program = (req.query.program || "").toUpperCase();
  const hits = readAll().filter(s => (s.program || "").toUpperCase() === program);
  res.send(`<h1>Search program=${{escapeHtml(program)}} (${{hits.length}})</h1><ul>${{hits.map(s=>`<li>${{escapeHtml(s.name)}} — ${{escapeHtml(s.email)}}</li>`).join("")}}</ul>`);
}});

app.listen(PORT, () => console.log(`Server running at http://localhost:${{PORT}}`));
""")

    # Task5 is same server - symlink note
    w(ROOT / "Lab14/Task5/README.txt", f"""Lab 14 Task 5 uses Task4/server.js routes:
GET /students, GET /students/:id, GET /search?program=BSCS
Run: cd ../Task4 && node server.js
Student: {N} · {R}
""")
    w(ROOT / "Lab14/Task6/README.txt", f"""Lab 14 Task 6 — Observe traffic
With Task4 server running, submit the form with Network panel open.
Server logs each request via middleware: console.log(req.method, req.url)
Student: {N} · {R}
""")


if __name__ == "__main__":
    lab12()
    lab13()
    lab14()
    print("Abdullah 12-14 scaffold complete")
