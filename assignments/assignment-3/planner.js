/* catalogue and RULES come from data.js. Declaring them again throws
   "already been declared" because classic scripts share one scope. */
const plan = [];

const catalogueHost = document.getElementById("catalogue");
const planHost = document.getElementById("plan");
const searchInput = document.getElementById("search");
const categorySelect = document.getElementById("category");
const statusLine = document.getElementById("status");
const budgetInput = document.getElementById("budget");
const budgetResult = document.getElementById("budget-result");

function money(amount) {
    return "PKR " + amount.toFixed(2);
}

function quantityLimit(record) {
    return Math.min(record.capacity, RULES.quantityCap);
}

function findSelected(id) {
    let index = 0;
    while (index < plan.length) {
        if (plan[index].id === id) {
            return plan[index];
        }
        index += 1;
    }
    return null;
}

function parseQuantity(raw) {
    const quantity = Number(raw);
    if (!Number.isInteger(quantity) || quantity < 1) {
        throw new Error("Enter a whole number of seats, at least 1.");
    }
    return quantity;
}

function calculateQuotation(items) {
    let subtotal = 0;
    let travellers = 0;
    for (let i = 0; i < items.length; i += 1) {
        subtotal += Number(items[i].price) * Number(items[i].quantity);
        travellers += Number(items[i].quantity);
    }
    const distinct = items.length;
    let discount = 0;
    if (distinct >= RULES.minDistinctForDiscount) {
        discount = subtotal * RULES.discountRate;
    }
    const service = distinct === 0 ? 0 : RULES.serviceCharge;
    const guide = travellers >= RULES.guideThreshold ? RULES.guideFee : 0;
    const total = subtotal - discount + service + guide;
    return { distinct, subtotal, discount, service, guide, travellers, total };
}

function visibleRecords() {
    const query = searchInput.value.trim().toLowerCase();
    const category = categorySelect.value;
    return catalogue.filter(function (item) {
        const nameMatches = item.name.toLowerCase().includes(query);
        const categoryMatches = category === "all" || item.category === category;
        return nameMatches && categoryMatches;
    });
}

function showStatus(message) {
    statusLine.textContent = message;
    statusLine.style.color = message ? "#b91c1c" : "#222222";
}

function renderCatalogue() {
    const records = visibleRecords();
    catalogueHost.replaceChildren();
    if (records.length === 0) {
        const empty = document.createElement("p");
        empty.className = "empty";
        empty.textContent = "No tours match that search. Use Show all tours to restore the list.";
        catalogueHost.appendChild(empty);
        return;
    }
    records.forEach(function (item) {
        const card = document.createElement("article");
        card.className = "card";
        const title = document.createElement("h3");
        title.textContent = item.name;
        const meta = document.createElement("p");
        meta.className = "meta";
        meta.textContent = item.category + " · " + money(item.price) + " per person · " + item.capacity + " seats";
        const copy = document.createElement("p");
        copy.textContent = item.description;
        const seats = document.createElement("p");
        seats.className = "meta";
        const limit = quantityLimit(item);
        seats.textContent = "You can book up to " + limit + " seats on this tour.";
        if (item.capacity <= 6) {
            seats.style.color = "#b45309";
        }
        const actions = document.createElement("div");
        actions.className = "card-actions";
        const qty = document.createElement("input");
        qty.type = "number";
        qty.min = "1";
        qty.value = "1";
        qty.id = "qty-" + item.id;
        qty.setAttribute("aria-label", "Seats for " + item.name);
        const add = document.createElement("button");
        add.type = "button";
        add.textContent = "Add to plan";
        add.addEventListener("click", function () {
            addItem(item.id);
        });
        actions.append(qty, add);
        card.append(title, meta, copy, seats, actions);
        catalogueHost.appendChild(card);
    });
}

function renderPlan() {
    planHost.replaceChildren();
    if (plan.length === 0) {
        const empty = document.createElement("p");
        empty.className = "empty";
        empty.textContent = "No tours selected. Every total below stays at zero.";
        planHost.appendChild(empty);
        return;
    }
    plan.forEach(function (item) {
        const row = document.createElement("div");
        row.className = "plan-row";
        const name = document.createElement("span");
        name.className = "plan-name";
        name.textContent = item.name;
        const qty = document.createElement("input");
        qty.type = "number";
        qty.min = "1";
        qty.value = String(item.quantity);
        qty.setAttribute("aria-label", "Change seats for " + item.name);
        qty.addEventListener("change", function () {
            updateQuantity(item.id, qty.value);
        });
        const cost = document.createElement("span");
        cost.className = "plan-cost";
        cost.textContent = money(item.price * item.quantity);
        const remove = document.createElement("button");
        remove.type = "button";
        remove.className = "ghost";
        remove.textContent = "Remove";
        remove.addEventListener("click", function () {
            removeItem(item.id);
        });
        row.append(name, qty, cost, remove);
        planHost.appendChild(row);
    });
}

function renderQuotation() {
    const quote = calculateQuotation(plan);
    document.getElementById("distinct-count").textContent = String(quote.distinct);
    document.getElementById("subtotal").textContent = money(quote.subtotal);
    document.getElementById("discount").textContent = money(quote.discount);
    document.getElementById("service").textContent = money(quote.service);
    document.getElementById("guide").textContent = money(quote.guide);
    document.getElementById("total").textContent = money(quote.total);
    const note = document.getElementById("rule-note");
    if (quote.distinct === 0) {
        note.textContent = "Add a tour to start a quotation.";
    } else if (quote.distinct < RULES.minDistinctForDiscount) {
        note.textContent = "Discount of " + RULES.discountPercentLabel + " starts at three different tours. Guide fee starts at " + RULES.guideThreshold + " travellers.";
    } else {
        note.textContent = RULES.discountPercentLabel + " discount applied. Guide fee is " + money(quote.guide) + ".";
    }
    console.log("Quotation", quote);
    assessBudget();
}

function addItem(id) {
    const record = catalogue.find(function (item) {
        return item.id === id;
    });
    const input = document.getElementById("qty-" + id);
    try {
        const seats = parseQuantity(input.value);
        const limit = quantityLimit(record);
        const existing = findSelected(id);
        const desired = existing ? existing.quantity + seats : seats;
        if (desired > limit) {
            throw new Error(record.name + " allows at most " + limit + " seats (capacity " + record.capacity + ", roll cap " + RULES.quantityCap + ").");
        }
        if (existing) {
            existing.quantity = desired;
        } else {
            plan.push({
                id: record.id,
                name: record.name,
                category: record.category,
                price: Number(record.price),
                quantity: desired
            });
        }
        showStatus("");
        renderPlan();
        renderQuotation();
    } catch (error) {
        showStatus(error.message);
    }
}

function updateQuantity(id, raw) {
    const record = catalogue.find(function (item) {
        return item.id === id;
    });
    const existing = findSelected(id);
    try {
        const seats = parseQuantity(raw);
        const limit = quantityLimit(record);
        if (seats > limit) {
            throw new Error("Maximum for " + record.name + " is " + limit + ".");
        }
        existing.quantity = seats;
        showStatus("");
    } catch (error) {
        showStatus(error.message);
    }
    renderPlan();
    renderQuotation();
}

function removeItem(id) {
    const index = plan.findIndex(function (item) {
        return item.id === id;
    });
    if (index >= 0) {
        plan.splice(index, 1);
    }
    showStatus("");
    renderPlan();
    renderQuotation();
}

function assessBudget() {
    const quote = calculateQuotation(plan);
    const text = budgetInput.value.trim();
    budgetResult.classList.remove("within", "exact", "over", "invalid");
    if (text === "") {
        budgetResult.textContent = "Enter a budget. Zero is a valid budget.";
        budgetResult.classList.add("invalid");
        budgetResult.style.color = "#b91c1c";
        return;
    }
    const amount = Number(text);
    if (!Number.isFinite(amount) || amount < 0) {
        budgetResult.textContent = "Budget must be a number, zero or greater.";
        budgetResult.classList.add("invalid");
        budgetResult.style.color = "#b91c1c";
        return;
    }
    const gap = amount - quote.total;
    if (gap > 0) {
        budgetResult.textContent = "Within budget. " + money(gap) + " remaining.";
        budgetResult.classList.add("within");
        budgetResult.style.color = "#067647";
    } else if (gap === 0) {
        budgetResult.textContent = "Exactly on budget. PKR 0.00 remaining.";
        budgetResult.classList.add("exact");
        budgetResult.style.color = "#1d4ed8";
    } else {
        budgetResult.textContent = "Over budget by " + money(Math.abs(gap)) + ".";
        budgetResult.classList.add("over");
        budgetResult.style.color = "#b45309";
    }
}

function fillCategories() {
    const seen = [];
    catalogue.forEach(function (item) {
        if (seen.indexOf(item.category) === -1) {
            seen.push(item.category);
            const option = document.createElement("option");
            option.value = item.category;
            option.textContent = item.category;
            categorySelect.appendChild(option);
        }
    });
}

document.getElementById("filters").addEventListener("submit", function (event) {
    event.preventDefault();
});

searchInput.addEventListener("input", renderCatalogue);
categorySelect.addEventListener("change", renderCatalogue);
budgetInput.addEventListener("input", assessBudget);

document.getElementById("reset-filters").addEventListener("click", function () {
    searchInput.value = "";
    categorySelect.value = "all";
    renderCatalogue();
});

document.getElementById("clear-plan").addEventListener("click", function () {
    if (plan.length === 0) {
        showStatus("The plan is already empty.");
        return;
    }
    const ok = confirm("Clear every tour from this plan?");
    if (!ok) {
        return;
    }
    plan.splice(0, plan.length);
    showStatus("");
    renderPlan();
    renderQuotation();
});

fillCategories();
renderCatalogue();
renderPlan();
renderQuotation();
