const express = require("express");
const app = express();
const PORT = 3002;
app.use(express.static("public"));
app.use(express.urlencoded({ extended: true }));
app.post("/contact", (req, res) => {
  const { name, message } = req.body;
  console.log(`New message from ${name || "(empty)"}`);
  if (!name || !message) {
    return res.status(400).send("<h1>400 Invalid data</h1><p>Name and message required. <a href='/contact.html'>Go back</a></p>");
  }
  res.send(`<h1>Thank you, ${name}!</h1><p>We received: ${message}</p><p>Abdullah Imran Lab 14 Task 2</p>`);
});
app.listen(PORT, () => console.log(`Open http://localhost:${PORT}/contact.html`));
