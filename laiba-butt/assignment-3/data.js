/* Northline Academy catalogue. Roll 266 ends in 6.
   Discount 5+6 = 11%. Service charge 100+(20*6) = 220. Quantity cap 2+6 = 8. */
const catalogue = [
    { id: "NA-01", name: "Python for Beginners", category: "Certificate", price: 18000, capacity: 20, description: "Eight weeks of Python, small exercises, and a short final project." },
    { id: "NA-02", name: "Web Foundations", category: "Certificate", price: 22000, capacity: 18, description: "HTML, CSS, and a published one-page site. Laptops available to borrow." },
    { id: "NA-03", name: "Spreadsheets for Analysis", category: "Certificate", price: 15000, capacity: 16, description: "Tables, charts, and lookup formulas used in office work." },
    { id: "NA-04", name: "UI Workshop Weekend", category: "Workshop", price: 12000, capacity: 12, description: "Two days of layout, type, and a critique of a screen you bring." },
    { id: "NA-05", name: "Git and Teamwork", category: "Workshop", price: 8000, capacity: 24, description: "Branches, pull requests, and a shared class repository." },
    { id: "NA-06", name: "Speaking for Presentations", category: "Short course", price: 9000, capacity: 15, description: "Four evenings on structure, slides, and a timed talk." },
    { id: "NA-07", name: "Excel for Finance", category: "Short course", price: 11000, capacity: 14, description: "Budgets, simple models, and checking someone else's sheet." },
    { id: "NA-08", name: "JavaScript Studio", category: "Certificate", price: 25000, capacity: 10, description: "DOM, events, and a small planner built in class." },
    { id: "NA-09", name: "Research Writing Sprint", category: "Workshop", price: 7000, capacity: 20, description: "One weekend on citations, paragraphs, and a revised abstract." }
];

const RULES = {
    student: "Laiba Butt",
    roll: "266",
    section: "A",
    discountRate: 0.11,
    discountPercentLabel: "11%",
    minDistinctForDiscount: 3,
    serviceCharge: 220,
    quantityCap: 8,
    materialsFee: 500
};

window.catalogue = catalogue;
window.RULES = RULES;
