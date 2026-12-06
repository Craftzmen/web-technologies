# Development log

Abdullah Imran · Roll 398 · Horizon Trail

## Stages

1. Shared data and the home summary. `data.js` holds nine tour objects. The embedded script walks that array with a `for` loop and writes the count, lowest price, and highest price. Checked result: 9 tours, PKR 38000.00, PKR 340000.00.
2. Planner behaviour. Cards are built from the array. Add, change, and remove update a separate `plan` array, then the quotation. Filtering the cards leaves `plan` alone.
3. Booking form. Errors sit next to the controls, a valid submit shows a summary built with `textContent`, and Reset clears the errors, the summary, and the character count.

## Bugs

**Planner page stayed blank.** Symptom: the quotation still showed the HTML defaults and no tour cards appeared. The console said `Identifier 'catalogue' has already been declared`. Cause: `data.js` and `planner.js` are classic scripts, so they share one global scope. Both files declared `const catalogue` and `const RULES`, and the second file stopped before `renderCatalogue`. Correction: `planner.js` uses the bindings from `data.js` and does not declare them again. Test: nine cards render, and adding Hunza Valley Week twice produces one row costing PKR 90000.00.

**Validator reported no h1.** Symptom: the W3C checker returned an info message on every page, “no heading level of 1”. Cause: the site name was a `p`, so the first real heading was an `h2`. Correction: the brand is an `h1`. Test: uploading `index.html`, `planner.html`, and `registration.html` again returned no messages.

## Design change

Add used to set the seat count to whatever was typed, so a second click with 1 left the row unchanged. The duplicate case needs a visible update, so Add now increases the quantity already stored, and the number box on the plan row is what sets an exact quantity. A value past the limit is rejected and the previous quantity stays.
