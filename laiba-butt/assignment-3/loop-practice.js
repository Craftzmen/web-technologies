/* Run alone with: node loop-practice.js
   A do...while body runs before the test. With an empty array that first
   pass would read fees[0], which is undefined, so the guard is required. */

const sampleFees = [18000, 22000, 12000];

function totalAtLeastOnce(fees) {
    if (fees.length === 0) {
        console.log("Guard: empty array, do...while not entered.");
        return 0;
    }
    let position = 0;
    let sum = 0;
    do {
        sum += fees[position];
        position += 1;
    } while (position < fees.length);
    return sum;
}

console.log("Practice total:", totalAtLeastOnce(sampleFees));
