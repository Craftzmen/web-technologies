# Development log

Laiba Butt · Roll 266 · Northline Academy

## Stages

1. Course data and the home snapshot. Nine objects, three categories. The embedded loop reported 9 courses, lowest PKR 7000.00, highest PKR 25000.00.
2. The planner table, selection, quotation order, and the workshop materials fee.
3. Registration checks, the summary, and Reset, including a start date of today.

## Bugs

**The planner table never filled.** Symptom: the fee panel stayed at the placeholder zeros and `#catalogue` had no rows. The console reported `Identifier 'catalogue' has already been declared`. Cause: `data.js` and `planner.js` are classic scripts and share one scope, so the second `const catalogue` aborted the file. Correction: `planner.js` reads the array declared in `data.js` and does not declare it again. Test: nine rows appear, and adding Python for Beginners twice keeps a single row.

**No level-1 heading.** Symptom: the W3C checker’s only note on each page was that no heading had level 1. Cause: the academy name was a paragraph, and the page titles were `h2`. Correction: the name in the teal bar is an `h1`. Test: a second upload of the three HTML files returned no messages.

## Design change

The materials fee was going to be PKR 500 times the number of workshop places. That double-charged a student who booked two seats on one weekend. The fee is now added once whenever the selection contains any Workshop, which matches the cost of opening a kit box for that booking. Removing the last workshop drops the fee to zero, which the quotation test confirms.
