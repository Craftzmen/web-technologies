const express = require("express");
const fs = require("fs");
const path = require("path");
const app = express();
const PORT = 3004;
const FILE = path.join(__dirname, "data", "students.json");
app.use(express.static("public"));
app.use(express.urlencoded({ extended: true }));
app.use((req, res, next) => { console.log(req.method, req.url); next(); });

const escapeHtml = (s="") => String(s).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'})[c]);
const readAll = () => fs.existsSync(FILE) ? JSON.parse(fs.readFileSync(FILE, "utf8")) : [];
const writeAll = list => fs.writeFileSync(FILE, JSON.stringify(list, null, 2));

app.post("/register", (req, res) => {
  const { name, email, phone, program, semester } = req.body;
  const errors = [];
  if (!name || !name.trim()) errors.push("Name is required");
  if (!email || !email.includes("@")) errors.push("Valid email is required");
  if (!/^03[0-9]{9}$/.test(phone || "")) errors.push("Phone must be 03XXXXXXXXX");
  const sem = Number(semester);
  if (!sem || sem < 1 || sem > 8) errors.push("Semester must be 1-8");
  if (errors.length) {
    return res.status(400).send(`<h1>400 Bad Request</h1><ul>${errors.map(e=>`<li>${escapeHtml(e)}</li>`).join("")}</ul><a href="/">Go back</a>`);
  }
  const record = { id: Date.now(), name: name.trim(), email, phone, program, semester: sem, createdAt: new Date().toISOString() };
  const all = readAll(); all.push(record); writeAll(all);
  res.send(`<h1>Registered</h1><table border="1" cellpadding="6"><tr><th>Field</th><th>Value</th></tr>
  <tr><td>ID</td><td>${record.id}</td></tr><tr><td>Name</td><td>${escapeHtml(record.name)}</td></tr>
  <tr><td>Email</td><td>${escapeHtml(record.email)}</td></tr><tr><td>Phone</td><td>${escapeHtml(record.phone)}</td></tr>
  <tr><td>Program</td><td>${escapeHtml(record.program)}</td></tr><tr><td>Semester</td><td>${record.semester}</td></tr></table>
  <p><a href="/students">All students</a></p>`);
});

app.get("/students", (req, res) => {
  const all = readAll();
  const rows = all.map(s => `<tr><td><a href="/students/${s.id}">${s.id}</a></td><td>${escapeHtml(s.name)}</td><td>${escapeHtml(s.email)}</td><td>${escapeHtml(s.program)}</td><td>${s.semester}</td></tr>`).join("");
  res.send(`<h1>Students (${all.length})</h1><table border="1" cellpadding="6"><tr><th>ID</th><th>Name</th><th>Email</th><th>Program</th><th>Sem</th></tr>${rows}</table><p><a href="/">Home</a></p>`);
});

app.get("/students/:id", (req, res) => {
  const s = readAll().find(x => String(x.id) === req.params.id);
  if (!s) return res.status(404).send("<h1>404 Not Found</h1>");
  res.send(`<h1>Student ${s.id}</h1><pre>${escapeHtml(JSON.stringify(s, null, 2))}</pre><a href="/students">Back</a>`);
});

app.get("/search", (req, res) => {
  const program = (req.query.program || "").toUpperCase();
  const hits = readAll().filter(s => (s.program || "").toUpperCase() === program);
  res.send(`<h1>Search program=${escapeHtml(program)} (${hits.length})</h1><ul>${hits.map(s=>`<li>${escapeHtml(s.name)} — ${escapeHtml(s.email)}</li>`).join("")}</ul>`);
});

app.listen(PORT, () => console.log(`Server running at http://localhost:${PORT}`));
