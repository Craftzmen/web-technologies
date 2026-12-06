function getUsers(){ return JSON.parse(localStorage.getItem('users')||'[]'); }
function setUsers(u){ localStorage.setItem('users', JSON.stringify(u)); }
