// Lab 11 Task 1 — Shopping cart · Abdullah Imran · 398
const cart = [
  { name: 'Notebook', price: 250, qty: 4 },
  { name: 'Mouse', price: 1200, qty: 1 },
  { name: 'USB Cable', price: 450, qty: 2 },
  { name: 'Keyboard', price: 2500, qty: 1 },
];

const lines = cart.map(item => `${item.name}: Rs. ${item.price * item.qty}`);
console.log(lines);

const expensive = cart.filter(item => item.price > 1000).map(item => item.name);
console.log('Expensive:', expensive);

const total = cart.reduce((sum, item) => sum + item.price * item.qty, 0);
console.log('Total bill: Rs.', total);

const mouse = cart.find(item => item.name === 'Mouse');
console.log(mouse);

console.table(cart);
