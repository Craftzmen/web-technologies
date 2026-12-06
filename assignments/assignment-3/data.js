/* Shared catalogue for Horizon Trail. Published on window because const
   stays inside this file and planner.js / index.html cannot see it otherwise. */
const catalogue = [
    { id: "HT-01", name: "Hunza Valley Week", category: "Domestic", price: 45000, capacity: 12, description: "Seven days through Karimabad, Attabad, and Khunjerab with breakfast and a shared jeep." },
    { id: "HT-02", name: "Skardu Lakes", category: "Domestic", price: 52000, capacity: 10, description: "Shangrila, Upper Kachura, and a day in Shigar Fort. Flights are not included." },
    { id: "HT-03", name: "Swat Summer", category: "Domestic", price: 38000, capacity: 14, description: "Malam Jabba and Mahodand with a local guide and hotel breakfast." },
    { id: "HT-04", name: "Istanbul Old City", category: "Regional", price: 185000, capacity: 8, description: "Six nights in Sultanahmet, Hagia Sophia, and a Bosphorus evening cruise." },
    { id: "HT-05", name: "Dubai Stopover", category: "Regional", price: 145000, capacity: 16, description: "Four nights, desert evening, and airport transfers. Visa help on request." },
    { id: "HT-06", name: "Baku City Break", category: "Regional", price: 160000, capacity: 9, description: "Old City walk, Flame Towers viewpoint, and a day in Gobustan." },
    { id: "HT-07", name: "Bali Coast", category: "International", price: 275000, capacity: 6, description: "Ubud and Seminyak, eight nights, breakfast, and a temple morning." },
    { id: "HT-08", name: "Rome Weekend", category: "International", price: 310000, capacity: 8, description: "Four nights near Termini with Colosseum and Vatican timed entry." },
    { id: "HT-09", name: "Kyoto Spring", category: "International", price: 340000, capacity: 5, description: "Seven nights, rail pass guidance, and two temple mornings with a guide." }
];

/* Roll 398 ends in 8. Discount 5+8 = 13%. Service 100+(20*8) = 260. Qty cap 2+8 = 10. */
const RULES = {
    student: "Abdullah Imran",
    roll: "398",
    section: "A",
    discountRate: 0.13,
    discountPercentLabel: "13%",
    minDistinctForDiscount: 3,
    serviceCharge: 260,
    quantityCap: 10,
    guideThreshold: 6,
    guideFee: 800
};

window.catalogue = catalogue;
window.RULES = RULES;
