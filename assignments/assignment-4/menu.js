/* Menu prices live here so the page never hardcodes a calculated result. */
const MENU = [
    {
        id: "burger",
        name: "Burger",
        options: [
            { id: "zinger", name: "Zinger", price: 450 },
            { id: "beef", name: "Beef", price: 550 },
            { id: "chicken", name: "Chicken", price: 350 },
            { id: "none", name: "None", price: 0 }
        ]
    },
    {
        id: "pizza",
        name: "Pizza",
        options: [
            { id: "small", name: "Small", price: 600 },
            { id: "medium", name: "Medium", price: 950 },
            { id: "large", name: "Large", price: 1400 },
            { id: "none", name: "None", price: 0 }
        ]
    },
    {
        id: "fries",
        name: "Fries",
        options: [
            { id: "regular", name: "Regular", price: 150 },
            { id: "loaded", name: "Loaded", price: 350 },
            { id: "cheese", name: "Cheese", price: 300 },
            { id: "none", name: "None", price: 0 }
        ]
    },
    {
        id: "beverage",
        name: "Beverage",
        options: [
            { id: "pepsi", name: "Pepsi", price: 100 },
            { id: "juice", name: "Juice", price: 200 },
            { id: "shake", name: "Shake", price: 300 },
            { id: "none", name: "None", price: 0 }
        ]
    },
    {
        id: "dessert",
        name: "Dessert",
        options: [
            { id: "icecream", name: "Ice Cream", price: 250 },
            { id: "brownie", name: "Brownie", price: 300 },
            { id: "cake", name: "Cake", price: 350 },
            { id: "none", name: "None", price: 0 }
        ]
    },
    {
        id: "sauce",
        name: "Sauce",
        options: [
            { id: "garlic", name: "Garlic", price: 50 },
            { id: "mayo", name: "Mayo", price: 40 },
            { id: "bbq", name: "BBQ", price: 60 },
            { id: "none", name: "None", price: 0 }
        ]
    }
];

const BILL = {
    discountStart: 2000,
    discountHigh: 4000,
    rateMid: 0.10,
    rateHigh: 0.15,
    deliveryCharge: 200
};
