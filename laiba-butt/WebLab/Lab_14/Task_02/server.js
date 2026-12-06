const express=require("express"); const app=express(); const PORT=3102;
app.use(express.static("public")); app.use(express.urlencoded({extended:true}));
app.post("/contact",(req,res)=>{
 const {name,message}=req.body; console.log(`New message from ${name||"(empty)"}`);
 if(!name||!message) return res.status(400).send("<h1>400</h1><p>Name & message required. <a href='/contact.html'>Back</a></p>");
 res.send(`<h1>Thanks, ${name}!</h1><p>${message}</p><p>Laiba Butt Lab 14</p>`);
});
app.listen(PORT,()=>console.log(`Open http://localhost:${PORT}/contact.html`));
