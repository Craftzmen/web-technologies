const express=require("express"); const app=express(); const PORT=3003;
app.use(express.static("public"));
app.get("/about",(req,res)=>res.send("<h1>About</h1><p>Node + Express setup by Abdullah Imran</p>"));
app.listen(PORT,()=>console.log(`Server running at http://localhost:${PORT}`));
