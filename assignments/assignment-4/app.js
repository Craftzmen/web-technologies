const customerForm = document.getElementById("customer-form");
const orderForm = document.getElementById("order-form");
const menuPanel = document.getElementById("menu-panel");
const menuBody = document.getElementById("menu-body");
const mealsInput = document.getElementById("meals");
const liveSubtotal = document.getElementById("live-subtotal");
const orderStatus = document.getElementById("order-status");
const customerRecap = document.getElementById("customer-recap");
const modalRoot = document.getElementById("modal-root");
const modalBody = document.getElementById("modal-body");

const customer = {
    name: "",
    contact: "",
    orderType: ""
};

function money(amount) {
    return "Rs. " + Number(amount).toLocaleString("en-PK");
}

function setFieldError(inputId, errorId, message) {
    const input = document.getElementById(inputId);
    const error = document.getElementById(errorId);
    error.textContent = message;
    input.classList.toggle("invalid", message !== "");
}

function normalizePhone(value) {
    return value.replace(/[\s-]/g, "");
}

function validateCustomer() {
    let ok = true;
    const name = document.getElementById("customer-name").value.trim();
    const contact = document.getElementById("contact").value.trim();
    const orderType = document.getElementById("order-type").value;
    const digits = normalizePhone(contact);

    if (name === "") {
        setFieldError("customer-name", "name-error", "Enter the customer name.");
        ok = false;
    } else {
        setFieldError("customer-name", "name-error", "");
    }

    if (!/^03[0-9]{9}$/.test(digits)) {
        setFieldError("contact", "contact-error", "Use a Pakistani mobile such as 0300-1234567.");
        ok = false;
    } else {
        setFieldError("contact", "contact-error", "");
    }

    if (orderType === "") {
        setFieldError("order-type", "type-error", "Choose an order type.");
        ok = false;
    } else {
        setFieldError("order-type", "type-error", "");
    }

    if (!ok) {
        return false;
    }
    customer.name = name;
    customer.contact = contact;
    customer.orderType = orderType;
    return true;
}

function fillCustomerRecap() {
    customerRecap.textContent = customer.name + " · " + customer.contact + " · " + customer.orderType;
}

function renderMenu() {
    menuBody.replaceChildren();
    MENU.forEach(function (category) {
        const card = document.createElement("article");
        card.className = "menu-card";
        const title = document.createElement("h3");
        title.textContent = category.name;
        const choices = document.createElement("div");
        choices.className = "choices";
        choices.setAttribute("role", "radiogroup");
        choices.setAttribute("aria-label", category.name);
        category.options.forEach(function (option) {
            const label = document.createElement("label");
            label.className = "choice";
            const radio = document.createElement("input");
            radio.type = "radio";
            radio.name = category.id;
            radio.value = option.id;
            radio.dataset.price = String(option.price);
            radio.dataset.label = option.name;
            if (option.id === "none") {
                radio.checked = true;
            }
            radio.addEventListener("change", function () {
                showStatus("", "");
                updateLiveSubtotal();
            });
            const text = document.createElement("span");
            text.textContent = option.name + " (" + option.price + ")";
            label.append(radio, text);
            choices.appendChild(label);
        });
        card.append(title, choices);
        menuBody.appendChild(card);
    });
}

function selectedItems() {
    const items = [];
    MENU.forEach(function (category) {
        const chosen = document.querySelector('input[name="' + category.id + '"]:checked');
        const option = category.options.find(function (item) {
            return item.id === chosen.value;
        });
        items.push({
            category: category.name,
            name: option.name,
            unitPrice: option.price,
            none: option.id === "none"
        });
    });
    return items;
}

function mealCount() {
    return Number(mealsInput.value);
}

function validMealCount() {
    const count = mealCount();
    if (!Number.isInteger(count) || count < 1 || count > 10) {
        document.getElementById("meals-error").textContent = "Enter a whole number of meals from 1 to 10.";
        mealsInput.classList.add("invalid");
        return false;
    }
    document.getElementById("meals-error").textContent = "";
    mealsInput.classList.remove("invalid");
    return true;
}

function unitTotal(items) {
    let sum = 0;
    for (let i = 0; i < items.length; i += 1) {
        sum += items[i].unitPrice;
    }
    return sum;
}

function subtotalOf(items, meals) {
    return unitTotal(items) * meals;
}

function discountFor(subtotal) {
    if (subtotal >= BILL.discountHigh) {
        return { rate: BILL.rateHigh, amount: subtotal * BILL.rateHigh };
    }
    if (subtotal >= BILL.discountStart) {
        return { rate: BILL.rateMid, amount: subtotal * BILL.rateMid };
    }
    return { rate: 0, amount: 0 };
}

function deliveryFor(orderType) {
    if (orderType === "Home Delivery") {
        return BILL.deliveryCharge;
    }
    return 0;
}

function calculateBill(items, meals, orderType) {
    const subtotal = subtotalOf(items, meals);
    const discount = discountFor(subtotal);
    const delivery = deliveryFor(orderType);
    const finalBill = subtotal - discount.amount + delivery;
    return {
        subtotal: subtotal,
        discountRate: discount.rate,
        discount: discount.amount,
        delivery: delivery,
        finalBill: finalBill
    };
}

function updateLiveSubtotal() {
    if (!validMealCount()) {
        liveSubtotal.textContent = "Rs. 0";
        return;
    }
    liveSubtotal.textContent = money(subtotalOf(selectedItems(), mealCount()));
}

function showStatus(message, kind) {
    orderStatus.textContent = message;
    orderStatus.className = "status" + (kind ? " " + kind : "");
}

function allNone(items) {
    for (let i = 0; i < items.length; i += 1) {
        if (!items[i].none) {
            return false;
        }
    }
    return true;
}

function closeModal() {
    modalRoot.classList.add("hidden");
}

function fillModal(items, meals, bill) {
    modalBody.replaceChildren();

    const meta = document.createElement("div");
    meta.className = "summary-meta";
    const lines = [
        ["Customer", customer.name],
        ["Contact", customer.contact],
        ["Order type", customer.orderType],
        ["Meals", String(meals)]
    ];
    lines.forEach(function (pair) {
        const line = document.createElement("p");
        const strong = document.createElement("strong");
        strong.textContent = pair[0] + ": ";
        line.appendChild(strong);
        line.appendChild(document.createTextNode(pair[1]));
        meta.appendChild(line);
    });
    modalBody.appendChild(meta);

    const table = document.createElement("table");
    table.className = "bill";
    const head = document.createElement("thead");
    const headRow = document.createElement("tr");
    ["#", "Category", "Selected item", "Unit price", "Total price"].forEach(function (label) {
        const th = document.createElement("th");
        th.textContent = label;
        headRow.appendChild(th);
    });
    head.appendChild(headRow);
    table.appendChild(head);

    const body = document.createElement("tbody");
    let index = 1;
    items.forEach(function (item) {
        if (item.none) {
            return;
        }
        const row = document.createElement("tr");
        const values = [
            String(index),
            item.category,
            item.name,
            String(item.unitPrice),
            String(item.unitPrice * meals)
        ];
        values.forEach(function (value) {
            const td = document.createElement("td");
            td.textContent = value;
            row.appendChild(td);
        });
        body.appendChild(row);
        index += 1;
    });
    table.appendChild(body);
    modalBody.appendChild(table);

    const totals = document.createElement("div");
    totals.className = "totals";
    const rateLabel = bill.discountRate === 0 ? "Discount" : "Discount (" + Math.round(bill.discountRate * 100) + "%)";
    const rows = [
        ["Subtotal", money(bill.subtotal)],
        [rateLabel, "−" + money(bill.discount).replace("Rs. ", "")],
        ["Delivery charges", money(bill.delivery)],
        ["Final payable amount", money(bill.finalBill)]
    ];
    rows.forEach(function (pair, i) {
        const line = document.createElement("p");
        if (i === rows.length - 1) {
            line.className = "final";
        }
        const left = document.createElement("span");
        left.textContent = pair[0];
        const right = document.createElement("span");
        right.textContent = pair[1];
        line.append(left, right);
        totals.appendChild(line);
    });
    modalBody.appendChild(totals);
}

function placeOrder(event) {
    event.preventDefault();
    showStatus("", "");
    if (!validateCustomer()) {
        showStatus("Check the customer details before placing the order.", "bad");
        return;
    }
    fillCustomerRecap();
    if (!validMealCount()) {
        return;
    }
    const items = selectedItems();
    if (allNone(items)) {
        showStatus("Select at least one menu item. None in every category cannot be ordered.", "bad");
        return;
    }
    const meals = mealCount();
    const bill = calculateBill(items, meals, customer.orderType);
    fillModal(items, meals, bill);
    modalRoot.classList.remove("hidden");
}

function resetOrder() {
    MENU.forEach(function (category) {
        const none = document.querySelector('input[name="' + category.id + '"][value="none"]');
        if (none) {
            none.checked = true;
        }
    });
    mealsInput.value = "1";
    showStatus("Selections were reset.", "ok");
    updateLiveSubtotal();
}

customerForm.addEventListener("submit", function (event) {
    event.preventDefault();
    if (!validateCustomer()) {
        return;
    }
    fillCustomerRecap();
    menuPanel.classList.remove("hidden");
    updateLiveSubtotal();
    menuPanel.scrollIntoView({ behavior: "smooth", block: "start" });
});

orderForm.addEventListener("submit", placeOrder);
mealsInput.addEventListener("input", function () {
    showStatus("", "");
    updateLiveSubtotal();
});
document.getElementById("reset-order").addEventListener("click", resetOrder);
document.getElementById("modify-order").addEventListener("click", closeModal);
document.getElementById("close-modal").addEventListener("click", closeModal);
modalRoot.addEventListener("click", function (event) {
    if (event.target === modalRoot) {
        closeModal();
    }
});
document.getElementById("confirm-order").addEventListener("click", function () {
    closeModal();
    showStatus("Order confirmed. Thank you, " + customer.name + ".", "ok");
    alert("Order confirmed for " + customer.name + ".");
});

renderMenu();
updateLiveSubtotal();
