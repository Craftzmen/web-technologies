const form = document.querySelector("#request-form");
const comments = document.getElementById("comments");
const commentCount = document.getElementById("comment-count");
const summary = document.getElementById("summary");
const summaryBody = document.getElementById("summary-body");

function showError(id, message) {
    const control = document.getElementById(id);
    const slot = document.getElementById(id + "-error");
    if (slot) {
        slot.textContent = message;
    }
    if (control) {
        control.classList.toggle("invalid", message !== "");
    }
}

function checkedValue(name) {
    const node = document.querySelector('input[name="' + name + '"]:checked');
    return node ? node.value : "";
}

function checkedList(name) {
    return Array.from(document.querySelectorAll('input[name="' + name + '"]:checked')).map(function (box) {
        return box.value;
    });
}

function beforeToday(value) {
    const picked = new Date(value + "T00:00:00");
    const today = new Date();
    today.setHours(0, 0, 0, 0);
    return picked < today;
}

function refreshCount() {
    commentCount.textContent = comments.value.length + " / 200";
}

function wipeFeedback() {
    ["fullname", "email", "age", "preferred-date", "track", "when", "support", "comments"].forEach(function (id) {
        showError(id, "");
    });
    summary.hidden = true;
    summaryBody.replaceChildren();
    refreshCount();
}

function checkForm() {
    let valid = true;
    const name = document.getElementById("fullname").value;
    if (name.trim() === "") {
        showError("fullname", "Name cannot be blank or only spaces.");
        valid = false;
    } else {
        showError("fullname", "");
    }

    const email = document.getElementById("email").value.trim();
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
        showError("email", "Use a valid email address.");
        valid = false;
    } else {
        showError("email", "");
    }

    const ageText = document.getElementById("age").value.trim();
    const age = Number(ageText);
    if (ageText === "" || !Number.isInteger(age) || age < 16 || age > 65) {
        showError("age", "Age must be a whole number from 16 to 65.");
        valid = false;
    } else {
        showError("age", "");
    }

    const when = document.getElementById("preferred-date").value;
    if (when === "") {
        showError("preferred-date", "Choose a start date.");
        valid = false;
    } else if (beforeToday(when)) {
        showError("preferred-date", "The start date cannot be earlier than today.");
        valid = false;
    } else {
        showError("preferred-date", "");
    }

    const track = document.getElementById("track").value;
    if (track === "") {
        showError("track", "Select a track.");
        valid = false;
    } else {
        showError("track", "");
    }

    const studyTime = checkedValue("when");
    if (studyTime === "") {
        showError("when", "Choose weekday evening or weekend.");
        valid = false;
    } else {
        showError("when", "");
    }

    const support = checkedList("support");
    if (support.length === 0) {
        showError("support", "Tick at least one support option.");
        valid = false;
    } else {
        showError("support", "");
    }

    if (comments.value.length > 200) {
        showError("comments", "Keep comments to 200 characters.");
        valid = false;
    } else {
        showError("comments", "");
    }

    return {
        valid: valid,
        data: {
            name: name.trim(),
            email: email,
            age: age,
            date: when,
            track: track,
            studyTime: studyTime,
            support: support.join(", "),
            comments: comments.value.trim()
        }
    };
}

function showSummary(data) {
    summaryBody.replaceChildren();
    const pairs = [
        ["Name", data.name],
        ["Email", data.email],
        ["Age", String(data.age)],
        ["Start date", data.date],
        ["Track", data.track],
        ["Study time", data.studyTime],
        ["Support", data.support],
        ["Comments", data.comments === "" ? "None" : data.comments]
    ];
    pairs.forEach(function (pair) {
        const line = document.createElement("p");
        const strong = document.createElement("strong");
        strong.textContent = pair[0] + ": ";
        line.appendChild(strong);
        line.appendChild(document.createTextNode(pair[1]));
        summaryBody.appendChild(line);
    });
    summary.hidden = false;
    console.log("Registration", data);
}

comments.addEventListener("input", refreshCount);
form.addEventListener("submit", function (event) {
    event.preventDefault();
    const result = checkForm();
    if (!result.valid) {
        summary.hidden = true;
        summaryBody.replaceChildren();
        return;
    }
    showSummary(result.data);
});
form.addEventListener("reset", function () {
    window.setTimeout(wipeFeedback, 0);
});
refreshCount();
