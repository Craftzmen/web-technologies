#!/usr/bin/env python3
"""Create Laiba Labs 12–14 with teal theme and different copy from Abdullah's pack."""
from pathlib import Path
import json
import shutil

ROOT = Path(__file__).resolve().parents[1] / "WebLab"
N, R = "Laiba Butt", "266"


def w(p: Path, t: str) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(t.strip() + "\n", encoding="utf-8")
    print(p.relative_to(ROOT.parent))


def main():
    # Lab 12
    w(ROOT / "Lab_12/Task_01/basics.html", f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>DOM Basics — {N}</title>
<style>body{{font-family:Calibri,Arial,sans-serif;padding:1.4rem;background:#f0fdfa;color:#134e4a}}
h1{{color:#0f766e}}.mark{{background:#fde68a;padding:.15rem .35rem;border-radius:4px}}.hide{{display:none}}
button{{margin:.2rem;padding:.5rem .85rem;background:#0f766e;color:#fff;border:0;border-radius:8px;font-weight:700;cursor:pointer}}
#panel{{margin-top:1rem;padding:1rem;background:#fff;border:1px solid #99f6e4;border-radius:12px}}</style></head>
<body>
<h1 id="heading">DOM Demo</h1>
<p id="blurb">{N} · Roll {R}</p>
<button id="t1">Change text</button><button id="t2">Toggle highlight</button><button id="t3">Hide / Show</button>
<div id="panel"><p id="line">This line reacts to the buttons.</p></div>
<script>
const h=document.querySelector('#heading'), line=document.querySelector('#line');
document.getElementById('t1').addEventListener('click',()=>h.textContent='Heading changed via DOM');
document.getElementById('t2').addEventListener('click',()=>h.classList.toggle('mark'));
document.getElementById('t3').addEventListener('click',()=>line.classList.toggle('hide'));
</script></body></html>""")

    w(ROOT / "Lab_12/Task_02/live-post.html", f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Live Post — {N}</title>
<style>body{{font-family:Calibri,Arial,sans-serif;background:#ecfdf5;padding:1.4rem}}
.box{{max-width:460px;margin:0 auto;background:#fff;border:1px solid #99f6e4;border-radius:14px;padding:1.2rem}}
h1{{color:#0f766e;font-size:1.2rem}} textarea{{width:100%;min-height:85px;box-sizing:border-box;padding:.5rem}}
button{{margin-top:.5rem;padding:.55rem 1rem;background:#0f766e;color:#fff;border:0;border-radius:8px;font-weight:700;cursor:pointer}}</style></head>
<body><div class="box"><h1>Character counter + posts</h1><p>{N} · {R}</p>
<form id="f"><textarea id="t" maxlength="180"></textarea><p>Count: <b id="c">0</b></p><button>Post</button></form>
<ul id="list"></ul></div>
<script>
const t=document.getElementById('t'), c=document.getElementById('c'), list=document.getElementById('list');
t.addEventListener('input',()=>c.textContent=t.value.length);
document.getElementById('f').addEventListener('submit',e=>{{e.preventDefault(); const v=t.value.trim(); if(!v)return; const li=document.createElement('li'); li.textContent=v; list.appendChild(li); t.value=''; c.textContent='0';}});
</script></body></html>""")

    w(ROOT / "Lab_12/Task_03/card-maker.html", f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Card Maker — {N}</title>
<style>body{{font-family:Calibri,Arial,sans-serif;background:#f0fdfa;padding:1rem;display:grid;gap:1rem;grid-template-columns:1fr 1fr}}
@media(max-width:800px){{body{{grid-template-columns:1fr}}}} label{{display:block;margin-top:.45rem;font-weight:700;color:#0f766e}}
input,textarea{{width:100%;padding:.4rem;box-sizing:border-box}} .preview{{background:#fff;border:1px solid #99f6e4;border-radius:12px;padding:1rem}}
.card{{min-height:150px;border-radius:12px;padding:1rem;color:#fff}} .hot{{color:#dc2626;font-weight:700}}
button{{margin-top:.7rem;padding:.5rem 1rem;background:#0f766e;color:#fff;border:0;border-radius:8px;font-weight:700;cursor:pointer}}</style></head>
<body>
<form id="m"><h2 style="color:#0f766e">Card maker · {N}</h2>
<label>Name</label><input id="name" value="Laiba Butt">
<label>Title</label><input id="role" value="BSCS Student">
<label>Bio</label><textarea id="bio" maxlength="150">Practising DOM events for Lab 12.</textarea>
<p>Chars: <span id="bc">0</span></p>
<label>Colour</label><input id="col" type="color" value="#0f766e">
<label>Photo URL</label><input id="pic" value="https://images.unsplash.com/photo-1494790108377-be9c29b29330?w=120&h=120&fit=crop">
<button>Save card</button></form>
<div><div class="preview"><h3>Preview</h3><div id="card" class="card"></div></div>
<div class="preview" style="margin-top:1rem"><h3>Saved</h3><div id="saved"></div></div></div>
<script>
const f={{name:document.getElementById('name'),role:document.getElementById('role'),bio:document.getElementById('bio'),col:document.getElementById('col'),pic:document.getElementById('pic')}};
const card=document.getElementById('card'), bc=document.getElementById('bc');
function draw(){{const n=f.bio.value.length; bc.textContent=n; bc.className=n>130?'hot':''; card.style.background=f.col.value;
card.innerHTML=`<img src="${{f.pic.value}}" width="70" height="70" style="border-radius:50%;object-fit:cover"><h3>${{f.name.value}}</h3><p>${{f.role.value}}</p><p style="font-size:.9rem;opacity:.95">${{f.bio.value}}</p>`;}}
Object.values(f).forEach(el=>el.addEventListener('input',draw)); draw();
document.getElementById('m').addEventListener('submit',e=>{{e.preventDefault(); const d=document.createElement('div'); d.style.cssText=`background:${{f.col.value}};color:#fff;padding:.7rem;border-radius:8px;margin:.4rem 0`; d.textContent=`${{f.name.value}} — ${{f.role.value}}`; document.getElementById('saved').appendChild(d);}});
</script></body></html>""")

    w(ROOT / "Lab_12/Task_04/tasks.html", f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Tasks — {N}</title>
<style>body{{font-family:Calibri,Arial,sans-serif;background:#ecfdf5;padding:1.4rem}}
.box{{max-width:460px;margin:0 auto;background:#fff;border:1px solid #99f6e4;border-radius:14px;padding:1.2rem}}
h1{{color:#0f766e;font-size:1.2rem}} .row{{display:flex;gap:.4rem}} input{{flex:1;padding:.45rem}}
button{{padding:.45rem .8rem;background:#0f766e;color:#fff;border:0;border-radius:8px;font-weight:700;cursor:pointer}}
li{{display:flex;justify-content:space-between;padding:.5rem 0;border-bottom:1px solid #ccfbf1;cursor:pointer}}
li.done span{{text-decoration:line-through;color:#64748b}} .x{{background:#dc2626}}</style></head>
<body><div class="box"><h1>Task list</h1><p>{N} · {R}</p>
<div class="row"><input id="in" placeholder="New task"><button id="add">Add</button></div>
<ul id="list"></ul><p id="stats">0 of 0 done</p></div>
<script>
const list=document.getElementById('list'), input=document.getElementById('in'), stats=document.getElementById('stats');
function upd(){{const a=list.querySelectorAll('li').length,d=list.querySelectorAll('li.done').length; stats.textContent=`${{d}} of ${{a}} done`;}}
function add(){{const t=input.value.trim(); if(!t)return; const li=document.createElement('li'); li.innerHTML=`<span>${{t}}</span><button class="x" type="button">✕</button>`; list.appendChild(li); input.value=''; upd();}}
document.getElementById('add').addEventListener('click',add);
input.addEventListener('keydown',e=>{{if(e.key==='Enter')add();}});
list.addEventListener('click',e=>{{if(e.target.classList.contains('x')){{e.target.parentElement.remove();upd();}} else if(e.target.closest('li')){{e.target.closest('li').classList.toggle('done');upd();}}}});
</script></body></html>""")

    # copy images
    src_img = Path("/Users/apple/University/web-tech/labs/WebLab/Lab12/Task5/images")
    dst_img = ROOT / "Lab_12/Task_05/images"
    dst_img.mkdir(parents=True, exist_ok=True)
    for f in src_img.glob("*.jpg"):
        shutil.copy(f, dst_img / f.name)

    w(ROOT / "Lab_12/Task_05/play.html", f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Events Play — {N}</title>
<style>body{{font-family:Calibri,Arial,sans-serif;background:#042f2e;color:#ccfbf1;padding:1.2rem}}
.box{{width:200px;height:110px;background:#0f766e;border-radius:10px;display:flex;align-items:center;justify-content:center;margin-bottom:1rem}}
.thumbs img{{width:70px;height:48px;object-fit:cover;margin-right:6px;cursor:pointer;border-radius:4px;border:2px solid transparent}}
.thumbs img.on{{border-color:#fbbf24}} #big{{width:300px;height:180px;object-fit:cover;border-radius:8px;transition:transform .2s}} #big.zoom{{transform:scale(1.2)}}
section{{background:#134e4a;padding:1rem;border-radius:10px;margin-bottom:1rem}}</style></head>
<body><h1>Mouse / keyboard · {N}</h1>
<section><h2>A</h2><div class="box" id="box">Hover me</div><p id="xy">x:— y:—</p></section>
<section><h2>B</h2><div class="thumbs">
<img class="on" src="images/t1.jpg" data-f="images/t1.jpg" alt="1"><img src="images/t2.jpg" data-f="images/t2.jpg" alt="2">
<img src="images/t3.jpg" data-f="images/t3.jpg" alt="3"><img src="images/t4.jpg" data-f="images/t4.jpg" alt="4"></div>
<img id="big" src="images/t1.jpg" alt="big"></section>
<section><h2>C</h2><p>Key: <b id="k">—</b> · Count: <b id="kc">0</b></p></section>
<script>
const box=document.getElementById('box');
box.addEventListener('mouseover',()=>box.style.background='#14b8a6');
box.addEventListener('mouseout',()=>box.style.background='#0f766e');
box.addEventListener('mousemove',e=>document.getElementById('xy').textContent=`x:${{e.clientX}} y:${{e.clientY}}`);
const big=document.getElementById('big');
document.querySelector('.thumbs').addEventListener('click',e=>{{if(e.target.tagName!=='IMG')return; document.querySelectorAll('.thumbs img').forEach(i=>i.classList.remove('on')); e.target.classList.add('on'); big.src=e.target.dataset.f;}});
big.addEventListener('dblclick',()=>big.classList.toggle('zoom'));
let n=0; document.addEventListener('keydown',e=>{{document.getElementById('k').textContent=e.key; document.getElementById('kc').textContent=++n;}});
</script></body></html>""")

    w(ROOT / "Lab_12/Task_06/nav.html", f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>JS Nav — {N}</title>
<style>*{{margin:0;padding:0;box-sizing:border-box}} body{{font-family:Calibri,Arial,sans-serif;background:#f0fdfa}}
nav{{background:#0f766e;color:#fff;padding:12px 16px;display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap}}
#btn{{display:none;background:transparent;border:1px solid #fff;color:#fff;padding:.3rem .55rem;border-radius:6px;cursor:pointer;font-size:1.2rem}}
.menu{{display:flex;gap:14px;list-style:none}} .menu a{{color:#ccfbf1;text-decoration:none;font-weight:700}}
main{{padding:1.4rem;color:#134e4a}}
@media(max-width:768px){{#btn{{display:block}} .menu{{display:none;flex-direction:column;width:100%;margin-top:.6rem}} .menu.open{{display:flex}}}}
</style></head>
<body>
<nav><strong>CS · LGU</strong><button id="btn" type="button">&#9776;</button>
<ul class="menu" id="menu"><li><a href="#">Home</a></li><li><a href="#">Courses</a></li><li><a href="#">Contact</a></li></ul></nav>
<main><h1>JS menu toggle</h1><p>{N} · {R}</p></main>
<script>
const menu=document.getElementById('menu');
document.getElementById('btn').addEventListener('click',()=>menu.classList.toggle('open'));
menu.querySelectorAll('a').forEach(a=>a.addEventListener('click',()=>menu.classList.remove('open')));
</script></body></html>""")

    # Lab 13 — reuse patterns with teal
    w(ROOT / "Lab_13/Task_01/check.html", f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Regex Check — {N}</title>
<style>body{{font-family:Calibri,Arial,sans-serif;background:#ecfdf5;display:flex;justify-content:center;padding:2rem}}
form{{background:#fff;padding:1.2rem;border-radius:14px;width:min(360px,100%);border:1px solid #99f6e4}}
h1{{color:#0f766e;font-size:1.15rem}} label{{display:block;margin-top:.55rem;font-weight:700}}
input{{width:100%;padding:.45rem;box-sizing:border-box}} input.bad{{border:2px solid #dc2626}} input.ok{{border:2px solid #16a34a}}
.err{{color:#dc2626;font-size:.8rem;display:block;min-height:1em}} button{{margin-top:1rem;width:100%;padding:.6rem;background:#0f766e;color:#fff;border:0;border-radius:8px;font-weight:700;cursor:pointer}}
#fine{{color:#0f766e;font-weight:700;margin-top:.7rem}}</style></head>
<body><form id="f" novalidate><h1>Email / Phone</h1><p>{N} · {R}</p>
<label>Email</label><input id="email"><small class="err" id="emailE"></small>
<label>Phone</label><input id="phone" placeholder="03XXXXXXXXX"><small class="err" id="phoneE"></small>
<button>Check</button><p id="fine"></p></form>
<script>
const er=/^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/, pr=/^03[0-9]{{9}}$/;
function fail(id,msg){{document.getElementById(id+'E').textContent=msg; document.getElementById(id).className='bad';}}
function pass(id){{document.getElementById(id+'E').textContent=''; document.getElementById(id).className='ok';}}
document.getElementById('f').addEventListener('submit',e=>{{e.preventDefault(); let v=true; document.getElementById('fine').textContent='';
const email=document.getElementById('email').value.trim(), phone=document.getElementById('phone').value.trim();
if(!er.test(email)){{fail('email','Enter a valid email'); v=false;}} else pass('email');
if(!pr.test(phone)){{fail('phone','Must match 03XXXXXXXXX'); v=false;}} else pass('phone');
if(v) document.getElementById('fine').textContent='Both look good ✓';}});
</script></body></html>""")

    w(ROOT / "Lab_13/Task_02/memo.html", f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Memos — {N}</title>
<style>body{{font-family:Calibri,Arial,sans-serif;background:#f0fdfa;padding:1.4rem}}
.box{{max-width:460px;margin:0 auto;background:#fff;border:1px solid #99f6e4;border-radius:14px;padding:1.2rem}}
h1{{color:#0f766e;font-size:1.15rem}} input{{width:68%;padding:.45rem}} button{{padding:.45rem .7rem;margin-left:.3rem;background:#0f766e;color:#fff;border:0;border-radius:8px;font-weight:700;cursor:pointer}}
#wipe{{background:#dc2626}} #dump{{margin-top:1rem;background:#042f2e;color:#5eead4;padding:.7rem;border-radius:8px;font:12px monospace;white-space:pre-wrap}}</style></head>
<body><div class="box"><h1>Memo pad (localStorage)</h1><p>{N} · {R}</p>
<input id="n" placeholder="Memo"><button id="add">Save</button><button id="wipe">Clear</button>
<ul id="list"></ul><pre id="dump"></pre></div>
<script>
const K='notes';
const load=()=>JSON.parse(localStorage.getItem(K)||'[]');
const save=a=>{{localStorage.setItem(K,JSON.stringify(a)); draw();}};
function draw(){{const a=load(); document.getElementById('list').innerHTML=a.map(x=>`<li>${{x}}</li>`).join(''); document.getElementById('dump').textContent='Local Storage\\nKey: notes\\nValue: '+JSON.stringify(a);}}
document.getElementById('add').addEventListener('click',()=>{{const t=document.getElementById('n').value.trim(); if(!t)return; const a=load(); a.push(t); save(a); document.getElementById('n').value='';}});
document.getElementById('wipe').addEventListener('click',()=>{{localStorage.removeItem(K); draw();}});
if(!localStorage.getItem(K)) save(['Revise regular expressions','Submit Lab 13 on GCR']); else draw();
</script></body></html>""")

    # Auth shared
    w(ROOT / "Lab_13/Task_04/store.js", "function getUsers(){return JSON.parse(localStorage.getItem('users')||'[]');}\nfunction setUsers(u){localStorage.setItem('users',JSON.stringify(u));}\n")

    w(ROOT / "Lab_13/Task_03/signup.html", f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Signup — {N}</title>
<style>body{{font-family:Calibri,Arial,sans-serif;background:#ecfdf5;padding:1rem}}
form{{max-width:420px;margin:0 auto;background:#fff;padding:1.2rem;border-radius:14px;border:1px solid #99f6e4}}
h1{{color:#0f766e;font-size:1.15rem}} label{{display:block;margin-top:.5rem;font-weight:700;color:#0f766e}}
input,select{{width:100%;padding:.4rem;box-sizing:border-box}} input.bad{{border:2px solid #dc2626}} input.ok{{border:2px solid #16a34a}}
.err{{color:#dc2626;font-size:.78rem;display:block;min-height:1em}} #meter{{height:8px;background:#e2e8f0;border-radius:4px;overflow:hidden;margin-top:.3rem}} #bar{{height:100%;width:0}}
button{{margin-top:1rem;width:100%;padding:.6rem;background:#0f766e;color:#fff;border:0;border-radius:8px;font-weight:700;cursor:pointer}} #msg{{color:#0f766e;font-weight:700;margin-top:.6rem}}</style></head>
<body><form id="reg" novalidate><h1>Sign up · {N}</h1>
<label>Full name</label><input id="fullname"><small class="err" id="fullnameE"></small>
<label>Email</label><input id="email"><small class="err" id="emailE"></small>
<label>Phone</label><input id="phone"><small class="err" id="phoneE"></small>
<label>CNIC</label><input id="cnic"><small class="err" id="cnicE"></small>
<label>Password</label><input id="password" type="password"><div id="meter"><div id="bar"></div></div><small id="st"></small><small class="err" id="passwordE"></small>
<label>Confirm</label><input id="confirm" type="password"><small class="err" id="confirmE"></small>
<label>Program</label><select id="program"><option value="">--</option><option>BSCS</option><option>BSSE</option><option>BSIT</option></select><small class="err" id="programE"></small>
<label><input type="radio" name="g" value="F"> Female</label> <label><input type="radio" name="g" value="M"> Male</label><small class="err" id="gE"></small>
<label><input type="checkbox" id="terms"> Agree</label><small class="err" id="termsE"></small>
<button>Create account</button><p id="msg"></p>
<p><a href="../Task_05/signin.html">Sign in</a></p></form>
<script src="../Task_04/store.js"></script>
<script>
const re={{name:/^[A-Za-z ]{{3,40}}$/,email:/^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/,phone:/^03[0-9]{{9}}$/,cnic:/^[0-9]{{5}}-[0-9]{{7}}-[0-9]$/,pass:/^(?=.*[a-z])(?=.*[A-Z])(?=.*\\d)(?=.*[^A-Za-z0-9]).{{8,}}$/}};
function bad(id,m){{document.getElementById(id+'E').textContent=m; const el=document.getElementById(id); if(el){{el.className='bad';}}}}
function good(id){{document.getElementById(id+'E').textContent=''; const el=document.getElementById(id); if(el){{el.className='ok';}}}}
function meter(p){{let s=0; if(p.length>=8)s++; if(/[A-Z]/.test(p))s++; if(/[a-z]/.test(p))s++; if(/\\d/.test(p))s++; if(/[^A-Za-z0-9]/.test(p))s++;
 const lab=['','Weak','Weak','Medium','Strong','Strong'], col=['','#dc2626','#dc2626','#f59e0b','#16a34a','#16a34a'];
 document.getElementById('bar').style.width=(s*20)+'%'; document.getElementById('bar').style.background=col[s]||'#dc2626'; document.getElementById('st').textContent=lab[s]||'';}}
document.getElementById('password').addEventListener('input',e=>meter(e.target.value));
function check(id){{
 const v=document.getElementById(id).value.trim();
 if(id==='fullname') return re.name.test(v)?(good(id),true):(bad(id,'3-40 letters/spaces'),false);
 if(id==='email'){{ if(!re.email.test(v)){{bad(id,'Invalid email');return false;}} if(getUsers().some(u=>u.email===v)){{bad(id,'Email taken');return false;}} good(id); return true; }}
 if(id==='phone') return re.phone.test(v)?(good(id),true):(bad(id,'03XXXXXXXXX'),false);
 if(id==='cnic') return re.cnic.test(v)?(good(id),true):(bad(id,'#####-#######-#'),false);
 if(id==='password') return re.pass.test(v)?(good(id),true):(bad(id,'Strong password needed'),false);
 if(id==='confirm') return v===document.getElementById('password').value?(good(id),true):(bad(id,'Must match'),false);
}}
document.getElementById('reg').addEventListener('submit',e=>{{
 e.preventDefault(); let ok=true; ['fullname','email','phone','cnic','password','confirm'].forEach(id=>{{if(!check(id))ok=false;}});
 if(!document.getElementById('program').value){{document.getElementById('programE').textContent='Pick a program'; ok=false;}} else document.getElementById('programE').textContent='';
 if(!document.querySelector('input[name=g]:checked')){{document.getElementById('gE').textContent='Pick gender'; ok=false;}} else document.getElementById('gE').textContent='';
 if(!document.getElementById('terms').checked){{document.getElementById('termsE').textContent='Accept terms'; ok=false;}} else document.getElementById('termsE').textContent='';
 if(!ok) return;
 const user={{fullname:fullname.value.trim(),email:email.value.trim(),phone:phone.value.trim(),cnic:cnic.value.trim(),password:password.value,program:program.value,gender:document.querySelector('input[name=g]:checked').value}};
 const users=getUsers(); users.push(user); setUsers(users);
 document.getElementById('msg').textContent='Saved! Opening sign-in…'; setTimeout(()=>location.href='../Task_05/signin.html',2000);
}});
</script></body></html>""")

    w(ROOT / "Lab_13/Task_04/users.html", f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Users Storage — {N}</title>
<style>body{{font-family:Calibri,Arial,sans-serif;background:#042f2e;color:#ccfbf1;padding:1.3rem}} pre{{background:#022c22;padding:1rem;border-radius:8px;white-space:pre-wrap}}</style></head>
<body><h1>users in localStorage</h1><p>{N} · {R}</p><pre id="o"></pre>
<p><a style="color:#5eead4" href="../Task_03/signup.html">Signup</a> · <a style="color:#5eead4" href="../Task_05/signin.html">Sign in</a></p>
<script src="store.js"></script>
<script>if(!getUsers().length) setUsers([{{fullname:'{N}',email:'laiba@example.com',phone:'03009876543',cnic:'35202-7654321-1',password:'Laiba@1234',program:'BSCS',gender:'F'}}]);
document.getElementById('o').textContent='Key: users\\n'+JSON.stringify(getUsers(),null,2);</script></body></html>""")

    w(ROOT / "Lab_13/Task_05/signin.html", f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Sign in — {N}</title>
<style>body{{font-family:Calibri,Arial,sans-serif;background:#ecfdf5;display:flex;justify-content:center;padding:2rem}}
form{{background:#fff;padding:1.2rem;border-radius:14px;width:min(340px,100%);border:1px solid #99f6e4}}
h1{{color:#0f766e}} input{{width:100%;padding:.45rem;box-sizing:border-box;margin:.3rem 0}}
button{{width:100%;padding:.55rem;background:#0f766e;color:#fff;border:0;border-radius:8px;font-weight:700;cursor:pointer;margin-top:.4rem}}
.err{{color:#dc2626;font-weight:700}}</style></head>
<body><form id="f"><h1>Sign in</h1><p>{N} · {R}</p>
<input id="email" type="email" placeholder="Email"><input id="password" type="password" placeholder="Password">
<label><input type="checkbox" id="show"> Show password</label>
<button>Enter</button><p class="err" id="err"></p>
<p><a href="../Task_03/signup.html">Create account</a></p></form>
<script src="../Task_04/store.js"></script>
<script>
document.getElementById('show').addEventListener('change',e=>document.getElementById('password').type=e.target.checked?'text':'password');
document.getElementById('f').addEventListener('submit',e=>{{e.preventDefault();
 const email=email.value?document.getElementById('email').value.trim():'';
 const emailV=document.getElementById('email').value.trim(), pass=document.getElementById('password').value;
 const user=getUsers().find(u=>u.email===emailV && u.password===pass);
 if(!user){{document.getElementById('err').textContent='Invalid email or password'; return;}}
 sessionStorage.setItem('currentUser', JSON.stringify({{email:user.email,fullname:user.fullname,program:user.program,phone:user.phone}}));
 location.href='home.html';
}});
</script></body></html>""")

    w(ROOT / "Lab_13/Task_05/home.html", f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Home — {N}</title>
<style>:root{{--bg:#f0fdfa;--fg:#134e4a;--card:#fff;--acc:#0f766e}} body.night{{--bg:#042f2e;--fg:#ccfbf1;--card:#134e4a;--acc:#5eead4}}
body{{font-family:Calibri,Arial,sans-serif;background:var(--bg);color:var(--fg);padding:1.2rem}}
.card{{background:var(--card);max-width:700px;margin:0 auto;padding:1.2rem;border-radius:14px}}
button{{margin:.2rem .3rem .2rem 0;padding:.45rem .8rem;background:var(--acc);color:#042f2e;border:0;border-radius:8px;font-weight:700;cursor:pointer}}
table{{width:100%;border-collapse:collapse;margin-top:1rem}} th,td{{border:1px solid #99f6e4;padding:7px;text-align:left}} th{{background:var(--acc);color:#fff}}</style></head>
<body><div class="card"><h1 id="hi">Home</h1><p id="info"></p>
<button id="theme">Dark mode</button><button id="out">Logout</button><button id="del" style="background:#dc2626;color:#fff">Delete account</button>
<h2>Users</h2><table><thead><tr><th>Name</th><th>Email</th><th>Program</th><th>Phone</th></tr></thead><tbody id="tb"></tbody></table></div>
<script src="../Task_04/store.js"></script>
<script>
const cur=JSON.parse(sessionStorage.getItem('currentUser')||'null'); if(!cur) location.href='signin.html';
document.getElementById('hi').textContent=`Hello, ${{cur.fullname}}`;
document.getElementById('info').textContent=`${{cur.email}} · ${{cur.program}} · ${{cur.phone}}`;
function draw(){{document.getElementById('tb').innerHTML=getUsers().map(u=>`<tr><td>${{u.fullname}}</td><td>${{u.email}}</td><td>${{u.program}}</td><td>${{u.phone}}</td></tr>`).join('');}}
draw(); if(localStorage.getItem('theme')==='dark') document.body.classList.add('night');
document.getElementById('theme').addEventListener('click',()=>{{document.body.classList.toggle('night'); localStorage.setItem('theme', document.body.classList.contains('night')?'dark':'light');}});
document.getElementById('out').addEventListener('click',()=>{{sessionStorage.removeItem('currentUser'); location.href='signin.html';}});
document.getElementById('del').addEventListener('click',()=>{{setUsers(getUsers().filter(u=>u.email!==cur.email)); sessionStorage.removeItem('currentUser'); alert('Deleted'); location.href='../Task_03/signup.html';}});
</script></body></html>""")

    w(ROOT / "Lab_13/Task_06/README.txt", f"""Task 6 preferences live on Task_05/home.html (theme + delete). {N} · {R}""")

    # Lab 14
    for task, port, name in [("Task_01", 3101, "lab14-t1-laiba"), ("Task_02", 3102, "lab14-t2-laiba"), ("Task_03", 3103, "lab14-t3-laiba"), ("Task_04", 3104, "lab14-t4-laiba")]:
        w(ROOT / f"Lab_14/{task}/package.json", json.dumps({"name": name, "version": "1.0.0", "dependencies": {"express": "^4.21.0"}}, indent=2))

    w(ROOT / "Lab_14/Task_01/app.js", f"""const express=require("express"); const app=express(); const PORT=3101;
app.get("/",(req,res)=>res.send("<h1>Lab 14 · {N}</h1><p><a href='/greet?name=Sara'>greet</a> · <a href='/square/7'>square</a></p>"));
app.get("/greet",(req,res)=>res.send(`<h1>Hi, ${{req.query.name||"Guest"}}!</h1><p>Roll {R}</p>`));
app.get("/square/:n",(req,res)=>{{const n=Number(req.params.n); res.send(`<h1>${{n}}² = ${{n*n}}</h1>`);}});
app.listen(PORT,()=>console.log(`Server running at http://localhost:${{PORT}}`));
""")

    w(ROOT / "Lab_14/Task_02/public/contact.html", f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>Contact — {N}</title>
<style>body{{font-family:Calibri,Arial,sans-serif;padding:1.4rem;background:#ecfdf5}} form{{max-width:380px;background:#fff;padding:1.2rem;border-radius:14px;border:1px solid #99f6e4}}
input,textarea{{width:100%;padding:.45rem;margin:.3rem 0;box-sizing:border-box}} button{{padding:.5rem 1rem;background:#0f766e;color:#fff;border:0;border-radius:8px;font-weight:700}}</style></head>
<body><h1>Contact</h1><p>{N} · {R}</p>
<form action="/contact" method="POST"><input name="name" placeholder="Name"><textarea name="message" rows="4" placeholder="Message"></textarea><button>Send</button></form>
</body></html>""")
    w(ROOT / "Lab_14/Task_02/server.js", f"""const express=require("express"); const app=express(); const PORT=3102;
app.use(express.static("public")); app.use(express.urlencoded({{extended:true}}));
app.post("/contact",(req,res)=>{{
 const {{name,message}}=req.body; console.log(`New message from ${{name||"(empty)"}}`);
 if(!name||!message) return res.status(400).send("<h1>400</h1><p>Name & message required. <a href='/contact.html'>Back</a></p>");
 res.send(`<h1>Thanks, ${{name}}!</h1><p>${{message}}</p><p>{N} Lab 14</p>`);
}});
app.listen(PORT,()=>console.log(`Open http://localhost:${{PORT}}/contact.html`));
""")

    w(ROOT / "Lab_14/Task_03/public/index.html", f"""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>Setup — {N}</title>
<style>body{{font-family:Calibri,Arial,sans-serif;padding:2rem;background:#f0fdfa;color:#134e4a}} a{{color:#0f766e;font-weight:700}}</style></head>
<body><h1>Lab 14 setup · {N} ({R})</h1><p><a href="/about">About</a></p></body></html>""")
    w(ROOT / "Lab_14/Task_03/server.js", f"""const express=require("express"); const app=express(); const PORT=3103;
app.use(express.static("public"));
app.get("/about",(req,res)=>res.send("<h1>About</h1><p>Express setup by {N}</p>"));
app.listen(PORT,()=>console.log(`Server running at http://localhost:${{PORT}}`));
""")

    w(ROOT / "Lab_14/Task_04/data/students.json", "[]")
    w(ROOT / "Lab_14/Task_04/public/index.html", f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>Register — {N}</title>
<style>body{{font-family:Calibri,Arial,sans-serif;background:#ecfdf5;padding:1.3rem}} form{{max-width:400px;background:#fff;padding:1.2rem;border-radius:14px;border:1px solid #99f6e4}}
label{{display:block;margin-top:.45rem;font-weight:700;color:#0f766e}} input,select{{width:100%;padding:.4rem;box-sizing:border-box}}
button{{margin-top:.9rem;padding:.55rem 1rem;background:#0f766e;color:#fff;border:0;border-radius:8px;font-weight:700}}</style></head>
<body><h1>Server registration</h1><p>{N} · {R}</p>
<form action="/register" method="POST">
<label>Name</label><input name="name"><label>Email</label><input name="email" type="email">
<label>Phone</label><input name="phone"><label>Program</label><select name="program"><option>BSCS</option><option>BSSE</option><option>BSIT</option></select>
<label>Semester</label><input name="semester" type="number" min="1" max="8" value="5">
<button>Submit</button></form>
<p><a href="/students">Students</a> · <a href="/search?program=BSCS">Search BSCS</a></p></body></html>""")

    w(ROOT / "Lab_14/Task_04/server.js", f"""const express=require("express"); const fs=require("fs"); const path=require("path");
const app=express(); const PORT=3104; const FILE=path.join(__dirname,"data","students.json");
app.use(express.static("public")); app.use(express.urlencoded({{extended:true}}));
app.use((req,res,next)=>{{console.log(req.method, req.url); next();}});
const esc=s=>String(s||"").replace(/[&<>"']/g,c=>({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}})[c]);
const readAll=()=>fs.existsSync(FILE)?JSON.parse(fs.readFileSync(FILE,"utf8")):[];
const writeAll=l=>fs.writeFileSync(FILE,JSON.stringify(l,null,2));
app.post("/register",(req,res)=>{{
 const {{name,email,phone,program,semester}}=req.body; const errors=[];
 if(!name||!name.trim()) errors.push("Name required");
 if(!email||!email.includes("@")) errors.push("Valid email required");
 if(!/^03[0-9]{{9}}$/.test(phone||"")) errors.push("Phone 03XXXXXXXXX");
 const sem=Number(semester); if(!sem||sem<1||sem>8) errors.push("Semester 1-8");
 if(errors.length) return res.status(400).send(`<h1>400</h1><ul>${{errors.map(e=>`<li>${{esc(e)}}</li>`).join("")}}</ul><a href="/">Back</a>`);
 const rec={{id:Date.now(),name:name.trim(),email,phone,program,semester:sem,createdAt:new Date().toISOString()}};
 const all=readAll(); all.push(rec); writeAll(all);
 res.send(`<h1>Saved</h1><table border="1" cellpadding="6"><tr><td>Name</td><td>${{esc(rec.name)}}</td></tr><tr><td>Email</td><td>${{esc(rec.email)}}</td></tr><tr><td>Phone</td><td>${{esc(rec.phone)}}</td></tr><tr><td>Program</td><td>${{esc(rec.program)}}</td></tr></table><p><a href="/students">All</a></p>`);
}});
app.get("/students",(req,res)=>{{
 const all=readAll();
 res.send(`<h1>Students (${{all.length}})</h1><table border="1" cellpadding="6"><tr><th>ID</th><th>Name</th><th>Email</th><th>Program</th></tr>${{all.map(s=>`<tr><td><a href="/students/${{s.id}}">${{s.id}}</a></td><td>${{esc(s.name)}}</td><td>${{esc(s.email)}}</td><td>${{esc(s.program)}}</td></tr>`).join("")}}</table>`);
}});
app.get("/students/:id",(req,res)=>{{
 const s=readAll().find(x=>String(x.id)===req.params.id); if(!s) return res.status(404).send("<h1>404</h1>");
 res.send(`<h1>Record</h1><pre>${{esc(JSON.stringify(s,null,2))}}</pre>`);
}});
app.get("/search",(req,res)=>{{
 const p=(req.query.program||"").toUpperCase(); const hits=readAll().filter(s=>(s.program||"").toUpperCase()===p);
 res.send(`<h1>Search ${{esc(p)}} (${{hits.length}})</h1><ul>${{hits.map(s=>`<li>${{esc(s.name)}}</li>`).join("")}}</ul>`);
}});
app.listen(PORT,()=>console.log(`Server running at http://localhost:${{PORT}}`));
""")

    w(ROOT / "Lab_14/Task_05/README.txt", f"""Task 5 routes live in Task_04/server.js (/students, /students/:id, /search). {N} · {R}""")
    w(ROOT / "Lab_14/Task_06/README.txt", f"""Task 6: Network panel + server console.log middleware in Task_04. {N} · {R}""")
    print("Laiba 12-14 scaffold done")


if __name__ == "__main__":
    main()
