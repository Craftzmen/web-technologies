const express=require("express"); const app=express(); const PORT=3101;
app.get("/",(req,res)=>res.send("<h1>Lab 14 · Laiba Butt</h1><p><a href='/greet?name=Sara'>greet</a> · <a href='/square/7'>square</a></p>"));
app.get("/greet",(req,res)=>res.send(`<h1>Hi, ${req.query.name||"Guest"}!</h1><p>Roll 266</p>`));
app.get("/square/:n",(req,res)=>{const n=Number(req.params.n); res.send(`<h1>${n}² = ${n*n}</h1>`);});
app.listen(PORT,()=>console.log(`Server running at http://localhost:${PORT}`));
