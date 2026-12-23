
const STORAGE_KEY = "gradepoint_calculation_history";

// Credit limits
const MAX_SUBJECT_CREDITS = 10;
const MAX_SEMESTER_CREDITS = 60;

let history = loadHistory();

function loadHistory() {
    try {
        const saved = JSON.parse(localStorage.getItem(STORAGE_KEY));
        return Array.isArray(saved) ? saved : [];
    } catch {
        return [];
    }
}

function saveHistory() {
    try {
        localStorage.setItem(STORAGE_KEY, JSON.stringify(history));
    } catch {
        alert("Unable to save history in this browser.");
    }
}

function addHistory(type, result, credits, points) {
    history.unshift({
        date: new Date().toLocaleString(),
        type,
        result: result.toFixed(2),
        credits,
        points: points.toFixed(2)
    });

    saveHistory();
    renderHistory();
}

// Tab navigation
document.querySelectorAll(".tab").forEach(button => {
    button.addEventListener("click", () => {
        document.querySelectorAll(".tab").forEach(tab =>
            tab.classList.remove("active")
        );

        document.querySelectorAll(".panel").forEach(panel =>
            panel.classList.remove("active")
        );

        button.classList.add("active");
        document.getElementById(button.dataset.tab).classList.add("active");

        if (button.dataset.tab === "history") {
            renderHistory();
        }
    });
});

// Create subject row
function addSubjectRow(name = "", credits = "", grade = "") {
    const row = document.createElement("div");
    row.className = "entry-row";

    row.innerHTML = `
        <input type="text" class="subject-name"
            placeholder="Subject name" maxlength="60">
        <input type="number" class="subject-credit"
            placeholder="Credits" min="0.01"
            max="${MAX_SUBJECT_CREDITS}" step="any">
        <input type="number" class="subject-grade"
            placeholder="0–10" min="0" max="10" step="any">
        <button type="button" class="remove-button"
            aria-label="Remove subject">×</button>
    `;

    row.querySelector(".subject-name").value = name;
    row.querySelector(".subject-credit").value = credits;
    row.querySelector(".subject-grade").value = grade;

    document.getElementById("subjectRows").appendChild(row);
}

// Create semester row
function addSemesterRow(number, sgpa = "", credits = "") {
    const row = document.createElement("div");
    row.className = "entry-row";

    row.innerHTML = `
        <input type="text" class="semester-name"
            value="Semester ${number}" readonly>
        <input type="number" class="semester-sgpa"
            placeholder="0–10" min="0" max="10" step="any">
        <input type="number" class="semester-credit"
            placeholder="Credits" min="0.01"
            max="${MAX_SEMESTER_CREDITS}" step="any">
        <button type="button" class="remove-button"
            aria-label="Remove semester">×</button>
    `;

    row.querySelector(".semester-sgpa").value = sgpa;
    row.querySelector(".semester-credit").value = credits;

    document.getElementById("semesterRows").appendChild(row);
}

function updateSemesterNames() {
    document.querySelectorAll(".semester-name").forEach((input, index) => {
        input.value = `Semester ${index + 1}`;
    });
}

// Remove rows
document.addEventListener("click", event => {
    if (event.target.classList.contains("remove-button")) {
        const rows = event.target.parentElement.parentElement;

        if (rows.children.length <= 1) {
            alert("At least one entry is required.");
            return;
        }

        event.target.parentElement.remove();
        updateSemesterNames();
    }
});

// Initial rows
for (let i = 0; i < 3; i++) {
    addSubjectRow();
    addSemesterRow(i + 1);
}

document.getElementById("addSubject").addEventListener("click", () => {
    addSubjectRow();
});

document.getElementById("addSemester").addEventListener("click", () => {
    const count = document.querySelectorAll(".semester-name").length;
    addSemesterRow(count + 1);
});

// Validate numeric input
function validNumber(input, label, minimum, maximum = Infinity) {
    const value = Number(input.value);

    if (
        input.value.trim() === "" ||
        !Number.isFinite(value) ||
        value < minimum ||
        value > maximum
    ) {
        throw new Error(
            `${label} must be between ${minimum} and ${maximum}.`
        );
    }

    return value;
}

// SGPA calculation
document.getElementById("calculateSGPA").addEventListener("click", () => {
    try {
        const rows = [...document.querySelectorAll("#subjectRows .entry-row")];

        let totalCredits = 0;
        let totalPoints = 0;

        rows.forEach((row, index) => {
            const credits = validNumber(
                row.querySelector(".subject-credit"),
                `Subject ${index + 1} credits`,
                0.01,
                MAX_SUBJECT_CREDITS
            );

            const grade = validNumber(
                row.querySelector(".subject-grade"),
                `Subject ${index + 1} grade point`,
                0,
                10
            );

            totalCredits += credits;
            totalPoints += credits * grade;
        });

        if (totalCredits <= 0) {
            throw new Error("Total credits must be greater than zero.");
        }

        const result = totalPoints / totalCredits;

        document.getElementById("sgpaValue").textContent = result.toFixed(2);
        document.getElementById("sgpaCredits").textContent = totalCredits;
        document.getElementById("sgpaPoints").textContent = totalPoints.toFixed(2);
        document.getElementById("sgpaResult").classList.remove("hidden");

        addHistory("SGPA", result, totalCredits, totalPoints);

    } catch (error) {
        alert(error.message);
    }
});

// CGPA calculation
document.getElementById("calculateCGPA").addEventListener("click", () => {
    try {
        const rows = [...document.querySelectorAll("#semesterRows .entry-row")];

        let totalCredits = 0;
        let totalPoints = 0;

        rows.forEach((row, index) => {
            const sgpa = validNumber(
                row.querySelector(".semester-sgpa"),
                `Semester ${index + 1} SGPA`,
                0,
                10
            );

            const credits = validNumber(
                row.querySelector(".semester-credit"),
                `Semester ${index + 1} credits`,
                0.01,
                MAX_SEMESTER_CREDITS
            );

            totalCredits += credits;
            totalPoints += sgpa * credits;
        });

        if (totalCredits <= 0) {
            throw new Error("Total credits must be greater than zero.");
        }

        const result = totalPoints / totalCredits;

        document.getElementById("cgpaValue").textContent = result.toFixed(2);
        document.getElementById("cgpaCredits").textContent = totalCredits;
        document.getElementById("cgpaPoints").textContent = totalPoints.toFixed(2);
        document.getElementById("cgpaResult").classList.remove("hidden");

        addHistory("CGPA", result, totalCredits, totalPoints);

    } catch (error) {
        alert(error.message);
    }
});

// Reset calculators
document.getElementById("resetSGPA").addEventListener("click", () => {
    document.getElementById("subjectRows").innerHTML = "";

    for (let i = 0; i < 3; i++) {
        addSubjectRow();
    }

    document.getElementById("sgpaResult").classList.add("hidden");
});

document.getElementById("resetCGPA").addEventListener("click", () => {
    document.getElementById("semesterRows").innerHTML = "";

    for (let i = 0; i < 3; i++) {
        addSemesterRow(i + 1);
    }

    document.getElementById("cgpaResult").classList.add("hidden");
});

// History
function renderHistory() {
    const body = document.getElementById("historyBody");
    body.innerHTML = "";

    document.getElementById("historyCount").textContent = history.length;

    document.getElementById("historySGPA").textContent =
        history.filter(item => item.type === "SGPA").length;

    document.getElementById("historyCGPA").textContent =
        history.filter(item => item.type === "CGPA").length;

    document.getElementById("emptyHistory").style.display =
        history.length ? "none" : "block";

    history.forEach(item => {
        const row = document.createElement("tr");

        [
            item.date,
            item.type,
            item.result,
            item.credits,
            item.points
        ].forEach(value => {
            const cell = document.createElement("td");
            cell.textContent = value;
            row.appendChild(cell);
        });

        body.appendChild(row);
    });
}

document.getElementById("refreshHistory").addEventListener("click", () => {
    history = loadHistory();
    renderHistory();
});

document.getElementById("clearHistory").addEventListener("click", () => {
    if (history.length === 0) {
        alert("There is no history to clear.");
        return;
    }

    if (confirm("Are you sure you want to clear all calculation history?")) {
        history = [];
        saveHistory();
        renderHistory();
    }
});

renderHistory();
