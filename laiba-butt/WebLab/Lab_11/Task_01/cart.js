// Shopping cart — Laiba Butt (266)
const basket = [
  { name: 'Notebook', price: 250, qty: 4 },
  { name: 'Mouse', price: 1200, qty: 1 },
  { name: 'USB Cable', price: 450, qty: 2 },
  { name: 'Keyboard', price: 2500, qty: 1 },
];
const lines = basket.map(i => `${i.name}: Rs. ${i.price * i.qty}`);
console.log(lines);
const pricey = basket.filter(i => i.price > 1000).map(i => i.name);
console.log('Expensive:', pricey);
const bill = basket.reduce((s, i) => s + i.price * i.qty, 0);
console.log('Total bill: Rs.', bill);
console.log(basket.find(i => i.name === 'Mouse'));
console.table(basket);
