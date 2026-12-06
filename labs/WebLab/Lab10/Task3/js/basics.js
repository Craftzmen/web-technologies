// Lab 10 Task 3 — Console warm-up · Abdullah Imran · 398
console.log('=== typeof demo ===');
let name = 'Abdullah Imran';
let age = 20;
let gpa = 3.6;
let passed = true;
let empty = null;
let missing;
console.log(typeof name, typeof age, typeof gpa, typeof passed, typeof empty, typeof missing);

console.log('=== string + number ===');
console.log("'5' + 3 =", '5' + 3);
console.log("Number('5') + 3 =", Number('5') + 3);

console.log('=== table of 5 ===');
for (let i = 1; i <= 10; i++) console.log(`5 x ${i} = ${5 * i}`);

console.log('=== even 1..50 ===');
let n = 1;
const evens = [];
while (n <= 50) { if (n % 2 === 0) evens.push(n); n++; }
console.log(evens.join(', '));

console.log('=== == vs === ===');
console.log("5 == '5' ->", 5 == '5');
console.log("5 === '5' ->", 5 === '5');
