// Lab 10 Task 3 — Laiba Butt (266)
console.log('--- typeof ---');
let fullName='Laiba Butt';
let semester=5;
let score=88.5;
let ok=true;
let blank=null;
let pending;
console.log(typeof fullName, typeof semester, typeof score, typeof ok, typeof blank, typeof pending);
console.log('--- coercion ---');
console.log("'5'+3 =>", '5'+3);
console.log("Number('5')+3 =>", Number('5')+3);
console.log('--- table of 6 ---');
for(let i=1;i<=10;i++) console.log(`6 x ${i} = ${6*i}`);
console.log('--- evens 1..50 ---');
let k=1; const ev=[];
while(k<=50){ if(k%2===0) ev.push(k); k++; }
console.log(ev.join(', '));
console.log('--- == vs === ---');
console.log("7 == '7'", 7=='7');
console.log("7 === '7'", 7==='7');
