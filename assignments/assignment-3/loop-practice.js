/* Run on its own: node loop-practice.js
   do...while always enters the body once. An empty list would read index 0
   as undefined and add NaN, so the length check has to happen first. */

const sampleFares = [45000, 52000, 38000];

function sumWithDoWhile(values) {
    if (values.length === 0) {
        console.log("Guard: skipped do...while because the array is empty.");
        return 0;
    }
    let index = 0;
    let total = 0;
    do {
        total += values[index];
        index += 1;
    } while (index < values.length);
    return total;
}

const total = sumWithDoWhile(sampleFares);
console.log("Sample fare total:", total);
