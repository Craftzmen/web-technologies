# Northline Academy — Assignment 3

Laiba Butt · Roll 266 · Section A

Northline Academy is a small site for evening classes in Lahore. `index.html` introduces the academy, `planner.html` prices a selection, and `registration.html` collects a dummy registration. All three pages use `style.css`. The course list in `data.js` is one array of nine objects, each with an id, a name, a category, a fee, a capacity, and a description. The categories are Certificate, Workshop, and Short course. The planner keeps a second array, `selection`.

HTML marks up the table and the form. CSS handles the teal layout and the budget colours. `addCourse` reads the places box with `.value`, walks `selection` in a `while` loop, and updates the quantity or `push`es a new object. Rows are created with `createElement` and `textContent`. User text is not assigned through `innerHTML`.

Inline, embedded, and external scripts are separated. The welcome button on the home page is an inline `onclick` that calls `alert` and nothing else. The snapshot of nine courses, the lowest fee, and the highest fee is an embedded script that uses a `for` loop. Those three numbers are not written by hand in the HTML. `planner.js` and `registration.js` are external files. They listen with `addEventListener` for click, input, change, and submit. No control uses both styles. `data.js` loads before `planner.js`, after the table exists. `loop-practice.js` is separate. Running `node loop-practice.js` totals a non-empty fee list with `do...while`. The loop would run once even on an empty array and read an undefined fee, so a length check comes first.

`quoteSelection` takes the selection and returns numbers: subtotal, discount, service charge, materials fee, and total. Display text is formatted afterwards to two decimal places. `readSeats` and `seatLimit` take an input and return a number. `seatLimit` uses `Math.min` of the course capacity and 8, because the roll ends in 6. The discount is 11% when three different courses are selected. The service charge is PKR 220.00 whenever the selection is not empty. `subtotal` is a `let` inside `quoteSelection`. Leaving it in the outer scope made a second quote add to the first. The local declaration starts each quote at zero.

The budget box returns a string. Converting a blank string with `Number` produces `0`, which is a valid budget, so the blank case is rejected before conversion. A negative or non-numeric entry is invalid. Zero is allowed and is compared with the final total.

The extra rule is a materials fee. If any selected course is a Workshop, PKR 500.00 is added once, because that class uses a printed kit. More workshop places do not raise the fee. It is not the discount and not the service charge. An empty plan, or a plan whose last workshop was removed, shows PKR 0.00 for materials.

The selection is not saved when the page is refreshed, and it is not copied into the registration form. The form only confirms the request on screen.

## Assistance declaration

An AI coding assistant drafted the structure, the fee functions, and these notes from the assignment brief. The course records, the materials-fee rule, and both hand quotations were checked against that brief. The individual demonstration still requires explaining this code and making an unseen change without the assistant.
