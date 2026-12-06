/* catalogue and RULES are already declared in data.js. */
const selection = [];

const tbody = document.getElementById("catalogue");
const emptyNote = document.getElementById("empty-note");
const planHost = document.getElementById("plan");
const searchBox = document.getElementById("search");
const categoryBox = document.getElementById("category");
const statusLine = document.getElementById("status");
const budgetBox = document.getElementById("budget");
const budgetResult = document.getElementById("budget-result");

function money(amount) {
    return "PKR " + Number(amount).toFixed(2);
}

function seatLimit(course) {
    return Math.min(course.capacity, RULES.quantityCap);
}

function lookupSelection(id) {
    let cursor = 0;
    while (cursor < selection.length) {
        if (selection[cursor].id === id) {
            return selection[cursor];
        }
        cursor += 1;
    }
    return null;
}

function readSeats(raw) {
    const seats = Number(String(raw).trim());
    if (!Number.isInteger(seats) || seats < 1) {
        throw new Error("Places must be a whole number of at least 1.");
    }
    return seats;
}

function materialsFor(items) {
    if (items.length === 0) {
        return 0;
    }
    for (let i = 0; i < items.length; i += 1) {
        if (items[i].category === "Workshop") {
            return RULES.materialsFee;
        }
    }
    return 0;
}

function quoteSelection(items) {
    let subtotal = 0;
    for (let i = 0; i < items.length; i += 1) {
        subtotal += Number(items[i].price) * Number(items[i].quantity);
    }
    const distinct = items.length;
    const discount = distinct >= RULES.minDistinctForDiscount ? subtotal * RULES.discountRate : 0;
    const service = distinct === 0 ? 0 : RULES.serviceCharge;
    const materials = materialsFor(items);
    const total = subtotal - discount + service + materials;
    return { distinct, subtotal, discount, service, materials, total };
}

function matchingCourses() {
    const query = searchBox.value.trim().toLowerCase();
    const category = categoryBox.value;
    return catalogue.filter(function (course) {
        const byName = course.name.toLowerCase().includes(query);
        const byCategory = category === "all" || course.category === category;
        return byName && byCategory;
    });
}

function paintStatus(message) {
    statusLine.textContent = message;
    statusLine.style.color = message ? "#b91c1c" : "#134e4a";
}

function renderTable() {
    const rows = matchingCourses();
    tbody.replaceChildren();
    emptyNote.hidden = rows.length !== 0;
    rows.forEach(function (course) {
        const tr = document.createElement("tr");
        const nameCell = document.createElement("td");
        const title = document.createElement("strong");
        title.textContent = course.name;
        const detail = document.createElement("div");
        detail.className = "muted";
        detail.textContent = course.category + " · " + course.description;
        nameCell.append(title, detail);
        const feeCell = document.createElement("td");
        feeCell.textContent = money(course.price);
        const placeCell = document.createElement("td");
        const limit = seatLimit(course);
        placeCell.textContent = "Up to " + limit;
        if (course.capacity < 12) {
            placeCell.style.color = "#b45309";
        }
        const addCell = document.createElement("td");
        const qty = document.createElement("input");
        qty.type = "number";
        qty.min = "1";
        qty.value = "1";
        qty.id = "qty-" + course.id;
        qty.setAttribute("aria-label", "Places for " + course.name);
        const add = document.createElement("button");
        add.type = "button";
        add.textContent = "Add";
        add.addEventListener("click", function () {
            addCourse(course.id);
        });
        addCell.append(qty, document.createTextNode(" "), add);
        tr.append(nameCell, feeCell, placeCell, addCell);
        tbody.appendChild(tr);
    });
}

function renderSelection() {
    planHost.replaceChildren();
    if (selection.length === 0) {
        const note = document.createElement("p");
        note.className = "muted";
        note.textContent = "No courses yet. The quotation stays at zero.";
        planHost.appendChild(note);
        return;
    }
    selection.forEach(function (course) {
        const row = document.createElement("div");
        row.className = "pick";
        const label = document.createElement("span");
        label.textContent = course.name;
        const qty = document.createElement("input");
        qty.type = "number";
        qty.min = "1";
        qty.value = String(course.quantity);
        qty.setAttribute("aria-label", "Places for " + course.name);
        qty.addEventListener("change", function () {
            changePlaces(course.id, qty.value);
        });
        const cost = document.createElement("span");
        cost.textContent = money(course.price * course.quantity);
        const remove = document.createElement("button");
        remove.type = "button";
        remove.className = "plain";
        remove.textContent = "Remove";
        remove.addEventListener("click", function () {
            dropCourse(course.id);
        });
        row.append(label, qty, cost, remove);
        planHost.appendChild(row);
    });
}

function renderQuote() {
    const quote = quoteSelection(selection);
    document.getElementById("distinct-count").textContent = String(quote.distinct);
    document.getElementById("subtotal").textContent = money(quote.subtotal);
    document.getElementById("discount").textContent = money(quote.discount);
    document.getElementById("service").textContent = money(quote.service);
    document.getElementById("materials").textContent = money(quote.materials);
    document.getElementById("total").textContent = money(quote.total);
    const note = document.getElementById("rule-note");
    if (quote.distinct === 0) {
        note.textContent = "Choose a course to see a fee.";
    } else if (quote.materials > 0 && quote.distinct < 3) {
        note.textContent = "Materials fee is on because a workshop is included. Discount starts at three courses.";
    } else if (quote.distinct < 3) {
        note.textContent = "Add a third course to unlock the " + RULES.discountPercentLabel + " discount.";
    } else {
        note.textContent = RULES.discountPercentLabel + " discount is on. Materials fee " + money(quote.materials) + ".";
    }
    console.log("Fee quote", quote);
    checkBudget();
}

function addCourse(id) {
    const course = catalogue.find(function (item) {
        return item.id === id;
    });
    const input = document.getElementById("qty-" + id);
    try {
        const places = readSeats(input.value);
        const limit = seatLimit(course);
        const existing = lookupSelection(id);
        const desired = existing ? existing.quantity + places : places;
        if (desired > limit) {
            throw new Error(course.name + " accepts at most " + limit + " places.");
        }
        if (existing) {
            existing.quantity = desired;
        } else {
            selection.push({
                id: course.id,
                name: course.name,
                category: course.category,
                price: Number(course.price),
                quantity: desired
            });
        }
        paintStatus("");
        renderSelection();
        renderQuote();
    } catch (error) {
        paintStatus(error.message);
    }
}

function changePlaces(id, raw) {
    const course = catalogue.find(function (item) {
        return item.id === id;
    });
    const existing = lookupSelection(id);
    try {
        const places = readSeats(raw);
        const limit = seatLimit(course);
        if (places > limit) {
            throw new Error("Maximum for " + course.name + " is " + limit + ".");
        }
        existing.quantity = places;
        paintStatus("");
    } catch (error) {
        paintStatus(error.message);
    }
    renderSelection();
    renderQuote();
}

function dropCourse(id) {
    const index = selection.findIndex(function (item) {
        return item.id === id;
    });
    if (index !== -1) {
        selection.splice(index, 1);
    }
    paintStatus("");
    renderSelection();
    renderQuote();
}

function checkBudget() {
    const quote = quoteSelection(selection);
    const text = budgetBox.value.trim();
    budgetResult.classList.remove("within", "exact", "over", "invalid");
    if (text === "") {
        budgetResult.textContent = "A blank budget is not valid. Enter 0 if you have nothing set aside.";
        budgetResult.classList.add("invalid");
        budgetResult.style.color = "#b91c1c";
        return;
    }
    const amount = Number(text);
    if (!Number.isFinite(amount) || amount < 0) {
        budgetResult.textContent = "Use a number that is zero or greater.";
        budgetResult.classList.add("invalid");
        budgetResult.style.color = "#b91c1c";
        return;
    }
    const difference = amount - quote.total;
    if (difference > 0) {
        budgetResult.textContent = "Within budget. " + money(difference) + " left.";
        budgetResult.classList.add("within");
        budgetResult.style.color = "#067647";
    } else if (difference === 0) {
        budgetResult.textContent = "Exactly on budget.";
        budgetResult.classList.add("exact");
        budgetResult.style.color = "#1d4ed8";
    } else {
        budgetResult.textContent = "Over budget by " + money(Math.abs(difference)) + ".";
        budgetResult.classList.add("over");
        budgetResult.style.color = "#b45309";
    }
}

function fillCategories() {
    const names = [];
    catalogue.forEach(function (course) {
        if (names.indexOf(course.category) === -1) {
            names.push(course.category);
            const option = document.createElement("option");
            option.value = course.category;
            option.textContent = course.category;
            categoryBox.appendChild(option);
        }
    });
}

document.querySelector("#filters").addEventListener("submit", function (event) {
    event.preventDefault();
});
searchBox.addEventListener("input", renderTable);
categoryBox.addEventListener("change", renderTable);
budgetBox.addEventListener("input", checkBudget);
document.getElementById("reset-filters").addEventListener("click", function () {
    searchBox.value = "";
    categoryBox.value = "all";
    renderTable();
});
document.getElementById("clear-plan").addEventListener("click", function () {
    if (selection.length === 0) {
        paintStatus("Nothing to clear.");
        return;
    }
    if (!confirm("Remove every course from this plan?")) {
        return;
    }
    selection.splice(0, selection.length);
    paintStatus("");
    renderSelection();
    renderQuote();
});

fillCategories();
renderTable();
renderSelection();
renderQuote();
