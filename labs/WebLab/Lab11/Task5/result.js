// Lab 11 Task 5 — Student result application · Abdullah Imran
const students = [
  { roll: 'FA23-BSCS-001', name: 'Ali', marks: [80, 75, 90, 85, 82] },
  { roll: 'FA23-BSCS-002', name: 'Sara', marks: [92, 88, 95, 90, 91] },
  { roll: 'FA23-BSCS-003', name: 'Usman', marks: [40, 45, 38, 50, 42] },
  { roll: 'FA23-BSCS-004', name: 'Hina', marks: [70, 68, 72, 75, 71] },
  { roll: 'FA23-BSCS-005', name: 'Bilal', marks: [55, 60, 58, 52, 57] },
  { roll: 'FA23-BSCS-006', name: 'Ayesha', marks: [88, 84, 86, 90, 87] },
  { roll: 'FA23-BSCS-007', name: 'Omar', marks: [30, 35, 28, 40, 33] },
  { roll: 'FA23-BSCS-008', name: 'Zainab', marks: [78, 80, 76, 74, 79] },
];

function getTotal(student) { return student.marks.reduce((s, m) => s + m, 0); }
function getPercentage(total) { return total / 5; }
function getGrade(percentage) {
  if (percentage >= 85) return 'A';
  if (percentage >= 80) return 'B+';
  if (percentage >= 75) return 'B';
  if (percentage >= 70) return 'C+';
  if (percentage >= 65) return 'C';
  if (percentage >= 50) return 'D';
  return 'F';
}

function enrich(list) {
  return list.map(s => {
    const total = getTotal(s);
    const pct = getPercentage(total);
    const grade = getGrade(pct);
    return { ...s, total, pct, grade, status: pct >= 50 ? 'PASS' : 'FAIL' };
  });
}

function renderTable(list) {
  const rows = enrich(list).map(s => `
    <tr class="${s.status === 'FAIL' ? 'fail' : ''}">
      <td>${s.roll}</td><td>${s.name}</td>
      ${s.marks.map(m => `<td>${m}</td>`).join('')}
      <td>${s.total}</td><td>${s.pct.toFixed(2)}</td><td>${s.grade}</td><td>${s.status}</td>
    </tr>`).join('');
  document.getElementById('tbody').innerHTML = rows;
  renderStats(list);
}

function renderStats(list) {
  const data = enrich(list);
  const avg = data.reduce((s, x) => s + x.pct, 0) / data.length;
  const topper = data.reduce((a, b) => (a.pct >= b.pct ? a : b));
  const passed = data.filter(x => x.status === 'PASS').length;
  const failed = data.length - passed;
  const highs = [0,1,2,3,4].map(i => Math.max(...list.map(s => s.marks[i])));
  document.getElementById('stats').textContent =
    `Class avg: ${avg.toFixed(2)}% · Topper: ${topper.name} · Passed: ${passed} · Failed: ${failed} · Highest/subject: ${highs.join(', ')}`;
}

function showAll() { renderTable(students); }
function showPassed() { renderTable(students.filter(s => getPercentage(getTotal(s)) >= 50)); }
function sortByPct() {
  const sorted = [...students].sort((a, b) => getPercentage(getTotal(b)) - getPercentage(getTotal(a)));
  renderTable(sorted);
}

console.table(enrich(students));
document.addEventListener('DOMContentLoaded', showAll);
