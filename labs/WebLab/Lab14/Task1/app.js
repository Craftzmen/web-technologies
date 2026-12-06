const express = require("express");
const app = express();
const PORT = 3001;
app.get("/", (req, res) => res.send("<h1>Lab 14 Task 1 — Abdullah Imran</h1><p><a href='/greet?name=Ali'>/greet?name=Ali</a> · <a href='/square/7'>/square/7</a></p>"));
app.get("/greet", (req, res) => {
  const name = req.query.name || "Guest";
  res.send(`<h1>Hello, ${name}!</h1><p>Query string demo · Roll 398</p>`);
});
app.get("/square/:n", (req, res) => {
  const n = Number(req.params.n);
  res.send(`<h1>${n}² = ${n * n}</h1>`);
});
app.listen(PORT, () => console.log(`Server running at http://localhost:${PORT}`));
