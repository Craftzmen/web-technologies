// Array ops — Laiba Butt
let marks=[56,89,34,72,95,48,67,81];
console.log('length', marks.length);
const sum=marks.reduce((s,m)=>s+m,0);
console.log('sum', sum, 'avg', (sum/marks.length).toFixed(2));
console.log('high/low', Math.max(...marks), Math.min(...marks));
console.log('asc', [...marks].sort((a,b)=>a-b));
console.log('desc', [...marks].sort((a,b)=>b-a));
console.log('grace', marks.map(m=>m+5));
console.log('passed', marks.filter(m=>m>=50));
console.log('failed', marks.filter(m=>m<50));
console.log('first>90', marks.find(m=>m>90));
console.log('has 34', marks.includes(34));
marks.push(60); console.log('push', marks);
marks.pop(); console.log('pop', marks);
marks.splice(2,1,40); console.log('splice', marks);
