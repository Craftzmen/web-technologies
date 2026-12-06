// Lab 11 Task 3 — Function library · Abdullah Imran
function isEven(n) { return n % 2 === 0; }
function factorial(n) {
  let r = 1;
  for (let i = 2; i <= n; i++) r *= i;
  return r;
}
function isPrime(n) {
  if (n < 2) return false;
  for (let i = 2; i * i <= n; i++) if (n % i === 0) return false;
  return true;
}
const celsiusToFahrenheit = (c) => c * 9 / 5 + 32;
function reverseString(s) { return [...s].reverse().join(''); }
function countVowels(s) { return (s.match(/[aeiou]/gi) || []).length; }
function maxOfThree(a, b, c) { return Math.max(a, b, c); }
function greet(name = 'Student') { return `Hello, ${name}`; }

console.log('isEven(4)', isEven(4), 'isEven(7)', isEven(7));
console.log('factorial(5)', factorial(5), 'factorial(0)', factorial(0));
console.log('isPrime(7)', isPrime(7), 'isPrime(9)', isPrime(9));
console.log('CtoF(0)', celsiusToFahrenheit(0), 'CtoF(37)', celsiusToFahrenheit(37));
console.log('reverse', reverseString('LGU'), reverseString('Web'));
console.log('vowels', countVowels('Abdullah'), countVowels('sky'));
console.log('max', maxOfThree(3, 9, 5), maxOfThree(-1, -8, -3));
console.log(greet(), greet('Abdullah Imran'));
