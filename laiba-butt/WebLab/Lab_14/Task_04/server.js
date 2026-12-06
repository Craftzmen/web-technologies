const express=require("express"); const fs=require("fs"); const path=require("path");
const app=express(); const PORT=3104; const FILE=path.join(__dirname,"data","students.json");
app.use(express.static("public")); app.use(express.urlencoded({extended:true}));
app.use((req,res,next)=>{console.log(req.method, req.url); next();});
const esc=s=>String(s||"").replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'})[c]);
const readAll=()=>fs.existsSync(FILE)?JSON.parse(fs.readFileSync(FILE,"utf8")):[];
const writeAll=l=>fs.writeFileSync(FILE,JSON.stringify(l,null,2));
app.post("/register",(req,res)=>{
 const {name,email,phone,program,semester}=req.body; const errors=[];
 if(!name||!name.trim()) errors.push("Name required");
 if(!email||!email.includes("@")) errors.push("Valid email required");
 if(!/^03[0-9]{9}$/.test(phone||"")) errors.push("Phone 03XXXXXXXXX");
 const sem=Number(semester); if(!sem||sem<1||sem>8) errors.push("Semester 1-8");
 if(errors.length) return res.status(400).send(`<h1>400</h1><ul>${errors.map(e=>`<li>${esc(e)}</li>`).join("")}</ul><a href="/">Back</a>`);
 const rec={id:Date.now(),name:name.trim(),email,phone,program,semester:sem,createdAt:new Date().toISOString()};
 const all=readAll(); all.push(rec); writeAll(all);
 res.send(`<h1>Saved</h1><table border="1" cellpadding="6"><tr><td>Name</td><td>${esc(rec.name)}</td></tr><tr><td>Email</td><td>${esc(rec.email)}</td></tr><tr><td>Phone</td><td>${esc(rec.phone)}</td></tr><tr><td>Program</td><td>${esc(rec.program)}</td></tr></table><p><a href="/students">All</a></p>`);
});
app.get("/students",(req,res)=>{
 const all=readAll();
 res.send(`<h1>Students (${all.length})</h1><table border="1" cellpadding="6"><tr><th>ID</th><th>Name</th><th>Email</th><th>Program</th></tr>${all.map(s=>`<tr><td><a href="/students/${s.id}">${s.id}</a></td><td>${esc(s.name)}</td><td>${esc(s.email)}</td><td>${esc(s.program)}</td></tr>`).join("")}</table>`);
});
app.get("/students/:id",(req,res)=>{
 const s=readAll().find(x=>String(x.id)===req.params.id); if(!s) return res.status(404).send("<h1>404</h1>");
 res.send(`<h1>Record</h1><pre>${esc(JSON.stringify(s,null,2))}</pre>`);
});
app.get("/search",(req,res)=>{
 const p=(req.query.program||"").toUpperCase(); const hits=readAll().filter(s=>(s.program||"").toUpperCase()===p);
 res.send(`<h1>Search ${esc(p)} (${hits.length})</h1><ul>${hits.map(s=>`<li>${esc(s.name)}</li>`).join("")}</ul>`);
});
app.listen(PORT,()=>console.log(`Server running at http://localhost:${PORT}`));
