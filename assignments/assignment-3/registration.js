const form = document.getElementById("request-form");
const comments = document.getElementById("comments");
const commentCount = document.getElementById("comment-count");
const summary = document.getElementById("summary");
const summaryBody = document.getElementById("summary-body");

function setError(id, message) {
    const field = document.getElementById(id);
    const error = document.getElementById(id + "-error");
    if (error) {
        error.textContent = message;
    }
    if (field) {
        field.classList.toggle("invalid", message !== "");
    }
}

function selectedRadio(name) {
    const chosen = document.querySelector('input[name="' + name + '"]:checked');
    return chosen ? chosen.value : "";
}

function selectedChecks() {
    return Array.from(document.querySelectorAll('input[name="addon"]:checked')).map(function (box) {
        return box.value;
    });
}

function isPastDate(value) {
    const chosen = new Date(value + "T00:00:00");
    const today = new Date();
    today.setHours(0, 0, 0, 0);
    return chosen < today;
}

function updateCount() {
    commentCount.textContent = comments.value.length + " / 200";
}

function clearFeedback() {
    ["fullname", "email", "age", "preferred-date", "destination", "style", "addon", "comments"].forEach(function (id) {
        setError(id, "");
    });
    summary.hidden = true;
    summaryBody.replaceChildren();
    updateCount();
}

function validate() {
    let ok = true;
    const name = document.getElementById("fullname").value;
    if (name.trim() === "") {
        setError("fullname", "Enter a name. Spaces alone are not a name.");
        ok = false;
    } else {
        setError("fullname", "");
    }

    const email = document.getElementById("email").value.trim();
    const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    if (!emailPattern.test(email)) {
        setError("email", "Enter an email in the form name@example.com.");
        ok = false;
    } else {
        setError("email", "");
    }

    const age = Number(document.getElementById("age").value);
    if (!Number.isInteger(age) || age < 16 || age > 65) {
        setError("age", "Age must be from 16 to 65.");
        ok = false;
    } else {
        setError("age", "");
    }

    const dateValue = document.getElementById("preferred-date").value;
    if (dateValue === "") {
        setError("preferred-date", "Choose a preferred date.");
        ok = false;
    } else if (isPastDate(dateValue)) {
        setError("preferred-date", "That date is earlier than today.");
        ok = false;
    } else {
        setError("preferred-date", "");
    }

    const destination = document.getElementById("destination").value;
    if (destination === "") {
        setError("destination", "Choose a destination focus.");
        ok = false;
    } else {
        setError("destination", "");
    }

    const style = selectedRadio("style");
    if (style === "") {
        setError("style", "Choose a travel style.");
        ok = false;
    } else {
        setError("style", "");
    }

    const addons = selectedChecks();
    if (addons.length === 0) {
        setError("addon", "Select at least one add-on.");
        ok = false;
    } else {
        setError("addon", "");
    }

    if (comments.value.length > 200) {
        setError("comments", "Comments must be 200 characters or fewer.");
        ok = false;
    } else {
        setError("comments", "");
    }

    return {
        ok: ok,
        data: {
            name: name.trim(),
            email: email,
            age: age,
            date: dateValue,
            destination: destination,
            style: style,
            addons: addons.join(", "),
            comments: comments.value.trim()
        }
    };
}

function showSummary(data) {
    summaryBody.replaceChildren();
    const rows = [
        ["Name", data.name],
        ["Email", data.email],
        ["Age", String(data.age)],
        ["Preferred date", data.date],
        ["Focus", data.destination],
        ["Style", data.style],
        ["Add-ons", data.addons],
        ["Comments", data.comments === "" ? "None" : data.comments]
    ];
    rows.forEach(function (pair) {
        const line = document.createElement("p");
        const label = document.createElement("strong");
        label.textContent = pair[0] + ": ";
        line.appendChild(label);
        line.appendChild(document.createTextNode(pair[1]));
        summaryBody.appendChild(line);
    });
    summary.hidden = false;
    console.log("Booking request", data);
}

comments.addEventListener("input", updateCount);

form.addEventListener("submit", function (event) {
    event.preventDefault();
    const result = validate();
    if (!result.ok) {
        summary.hidden = true;
        summaryBody.replaceChildren();
        return;
    }
    showSummary(result.data);
});

form.addEventListener("reset", function () {
    window.setTimeout(clearFeedback, 0);
});

updateCount();
