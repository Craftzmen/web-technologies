# Horizon Trail — Assignment 3

Abdullah Imran · Roll 398 · Section A

Horizon Trail is three HTML pages that share `style.css`. `index.html` introduces the agency, `planner.html` prices a trip, and `registration.html` takes a dummy booking request. `data.js` holds the tours as one array of nine objects. Each object has an id, a name, a category, a price, a capacity, and a description, under Domestic, Regional, or International. The planner keeps a second array, `plan`, for the chosen tours.

HTML supplies the controls and empty slots such as `#catalogue`. CSS sets the layout and the budget colours. `addItem` reads a seat box through `.value`, searches `plan` with a `while` loop, and either updates that object or uses `push`. `renderPlan` builds each row with `createElement` and `textContent`, so typed text is never inserted with `innerHTML`.

The three script styles do different jobs. The welcome button uses an inline `onclick` that only calls `alert`. The home summary is an embedded script: a `for` loop walks the prices and fills the count, the lowest price, and the highest price. `planner.js` and `registration.js` are external, and they use `addEventListener` for click, input, change, and submit. `data.js` is loaded first, after the markup. `loop-practice.js` stays off the pages. It runs a `do...while` over a non-empty fare list with `node loop-practice.js`. An empty list would still enter that loop once and read an undefined item, so the file returns first.

`calculateQuotation` accepts the plan and returns numeric fields for the subtotal, discount, service charge, guide fee, and total. The page adds `PKR` and two decimal places only when it displays them. `parseQuantity` and `quantityLimit` also take a value and return a number. `quantityLimit` uses `Math.min` so seats cannot pass the tour capacity or the roll cap of 10. Roll 398 ends in 8, so the discount is 13% from three different tours, and the service charge is PKR 260.00 on any non-empty plan. `subtotal` is declared with `let` inside `calculateQuotation`. An earlier version left it outside the function, and the next quotation added onto the old total. Moving the variable inside the function made each run start at zero.

The budget field is text. `Number("")` is `0`, so a blank box would look like a real budget of zero. The code checks for a blank string before it converts. Only then does it use `Number`. A negative value or a value that is not a finite number is invalid. A typed `0` is accepted and compared with the total.

The extra rule is a guide fee. Six or more travellers need their own guide, so PKR 800.00 is added once, after the service charge. The fee is not the discount and not the service charge. An empty plan sets every money value, including the fee, to zero.

The plan is kept only in memory on the planner page. A refresh does not restore it, and the booking form does not receive it. There is no server, so the confirmation stays in the browser.

## Assistance declaration

An AI coding assistant drafted the page structure, the calculation functions, and these notes from the assignment brief and the Assignment 2 Horizon Trail topic. The tour records, the guide-fee rule, and the quotations were checked against the brief and against hand arithmetic. The demonstration still requires explaining and changing this code without the assistant.
