// Function library — Laiba Butt
function isEven(n){ return n%2===0; }
function factorial(n){ let r=1; for(let i=2;i<=n;i++) r*=i; return r; }
function isPrime(n){ if(n<2) return false; for(let i=2;i*i<=n;i++) if(n%i===0) return false; return true; }
const celsiusToFahrenheit = c => c*9/5+32;
function reverseString(s){ return [...s].reverse().join(''); }
function countVowels(s){ return (s.match(/[aeiou]/gi)||[]).length; }
function maxOfThree(a,b,c){ return Math.max(a,b,c); }
function greet(name='Learner'){ return `Hello, ${name}`; }
console.log('isEven', isEven(4), isEven(7));
console.log('factorial', factorial(5), factorial(0));
console.log('isPrime', isPrime(7), isPrime(9));
console.log('CtoF', celsiusToFahrenheit(0), celsiusToFahrenheit(37));
console.log('reverse', reverseString('Laiba'), reverseString('CSS'));
console.log('vowels', countVowels('Laiba Butt'), countVowels('rhythm'));
console.log('max', maxOfThree(2,8,5), maxOfThree(-2,-9,-4));
console.log(greet(), greet('Laiba Butt'));
