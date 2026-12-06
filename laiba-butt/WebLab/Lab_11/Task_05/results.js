// Result app — Laiba Butt
const cohort = [
  { roll:'FA23-BSCS-011', name:'Ali', marks:[80,75,90,85,82] },
  { roll:'FA23-BSCS-012', name:'Sara', marks:[92,88,95,90,91] },
  { roll:'FA23-BSCS-013', name:'Usman', marks:[40,45,38,50,42] },
  { roll:'FA23-BSCS-014', name:'Hina', marks:[70,68,72,75,71] },
  { roll:'FA23-BSCS-015', name:'Bilal', marks:[55,60,58,52,57] },
  { roll:'FA23-BSCS-016', name:'Ayesha', marks:[88,84,86,90,87] },
  { roll:'FA23-BSCS-017', name:'Omar', marks:[30,35,28,40,33] },
  { roll:'FA23-BSCS-018', name:'Zainab', marks:[78,80,76,74,79] },
];
function getTotal(s){ return s.marks.reduce((a,b)=>a+b,0); }
function getPercentage(t){ return t/5; }
function getGrade(p){
  if(p>=85)return'A'; if(p>=80)return'B+'; if(p>=75)return'B';
  if(p>=70)return'C+'; if(p>=65)return'C'; if(p>=50)return'D'; return'F';
}
function enrich(list){
  return list.map(s=>{
    const total=getTotal(s); const pct=getPercentage(total); const grade=getGrade(pct);
    return {...s,total,pct,grade,status:pct>=50?'PASS':'FAIL'};
  });
}
function renderTable(list){
  document.getElementById('tbody').innerHTML = enrich(list).map(s=>`
    <tr class="${s.status==='FAIL'?'fail':''}">
      <td>${s.roll}</td><td>${s.name}</td>
      ${s.marks.map(m=>`<td>${m}</td>`).join('')}
      <td>${s.total}</td><td>${s.pct.toFixed(2)}</td><td>${s.grade}</td><td>${s.status}</td>
    </tr>`).join('');
  stats(list);
}
function stats(list){
  const data=enrich(list);
  const avg=data.reduce((s,x)=>s+x.pct,0)/data.length;
  const top=data.reduce((a,b)=>a.pct>=b.pct?a:b);
  const pass=data.filter(x=>x.status==='PASS').length;
  const highs=[0,1,2,3,4].map(i=>Math.max(...list.map(s=>s.marks[i])));
  document.getElementById('stats').textContent=`Avg ${avg.toFixed(2)}% · Topper ${top.name} · Pass ${pass} / Fail ${data.length-pass} · Subject highs: ${highs.join(', ')}`;
}
function showAll(){ renderTable(cohort); }
function showPassed(){ renderTable(cohort.filter(s=>getPercentage(getTotal(s))>=50)); }
function sortByPct(){ renderTable([...cohort].sort((a,b)=>getPercentage(getTotal(b))-getPercentage(getTotal(a)))); }
console.table(enrich(cohort));
document.addEventListener('DOMContentLoaded', showAll);
