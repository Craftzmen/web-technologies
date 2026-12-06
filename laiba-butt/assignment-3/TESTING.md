# Testing

Laiba Butt · Roll 266 · Northline Academy  
Checked in Chrome and in Playwright’s WebKit build. “Today” in the date checks is 6 December 2026.

| # | Input / action | Expected | Actual | Result |
|---|----------------|----------|--------|--------|
| 1 | Open the planner with nothing selected | Every money value PKR 0.00 | Subtotal, discount, service, materials, and total are PKR 0.00 | Pass |
| 2 | Add Python for Beginners with 1, then add it again with 1 | One row, quantity increased | One Python row. After a later add of 1 on top of 2, the line cost was PKR 54000.00 (3 × 18000), still a single row | Pass |
| 3 | Set Python places to 8 (capacity 20, roll cap 8) | Accepted | Quantity stays 8, no error | Pass |
| 4 | Set Python places to 9 | Rejected, 8 kept | “Maximum for Python for Beginners is 8.” Quantity stays 8 | Pass |
| 5 | Python 1 + Web Foundations 1, then add UI Workshop Weekend | No discount at two courses; 11% and materials at three | Two courses: discount PKR 0.00. Three: subtotal PKR 52000.00, discount PKR 5720.00, service PKR 220.00, materials PKR 500.00, total PKR 47000.00 | Pass |
| 6 | Remove the workshop | Discount and materials both drop | Discount PKR 0.00, materials PKR 0.00, distinct 2 | Pass |
| 7 | Search `  pYtHoN ` with Python already selected | Python row only; selection kept | Table shows “Python for Beginners”. The plan still contains Python | Pass |
| 8 | Search `no-such` | Empty-state message | “Nothing matches. Clear the search to see every course.” is visible | Pass |
| 9 | Budget typed as the current final total | Exactly on budget | “Exactly on budget.” | Pass |
| 10 | Blank, `0`, and `-3` | Blank and negative invalid; zero valid | Blank: “A blank budget is not valid…”. `-3`: “Use a number that is zero or greater.” `0` is accepted and reports over budget by the current total | Pass |
| 11 | Submit with spaces for a name, a bad email, age 15, date 2024-05-01, and no checkbox | Errors, no summary | Name, past-date, and support errors shown. Summary stays hidden | Pass |
| 12 | Valid registration (age 16, date 2026-12-06, Software, Weekend, Printed certificate), then Reset | Summary, then a cleared form | Summary shows the entered values. After Reset it is hidden, the count is `0 / 200`, and the name box is empty | Pass |

Show every course restores the full table without clearing the selection. The console reported no JavaScript errors on these passes.

## Manual quotations

Roll digit 6. Discount 11%. Service charge PKR 220. Materials PKR 500 if any Workshop is selected. Quantity cap is the smaller of capacity and 8.

**Quotation A.** Python × 1, Web Foundations × 1, UI Workshop Weekend × 1.

- Subtotal = 18000 + 22000 + 12000 = 52000
- Distinct = 3, discount = 52000 × 0.11 = 5720
- A workshop is present, so materials = 500
- Total = 52000 − 5720 + 220 + 500 = 47000

Program: PKR 52000.00, PKR 5720.00, PKR 220.00, PKR 500.00, PKR 47000.00. Match.

**Quotation B.** Python × 2, Web Foundations × 2, JavaScript Studio × 2. No workshop.

- Subtotal = 18000×2 + 22000×2 + 25000×2 = 130000
- Discount = 130000 × 0.11 = 14300
- Materials = 0
- Total = 130000 − 14300 + 220 + 0 = 115920

Program: PKR 130000.00, PKR 14300.00, PKR 220.00, PKR 0.00, PKR 115920.00. Match.

## Browsers, narrow layout, console, HTML

Every case above was run in Google Chrome. At 390px the navigation wraps, the course table scrolls sideways, and the quotation sits below the table. The console was clear. Playwright WebKit and Firefox are not installed here, and Safari’s Apple-Events JavaScript switch is off, so these fee cases were not driven a second time in Safari.

W3C Nu Html Checker file upload reported no errors and no warnings on `index.html`, `planner.html`, and `registration.html` after the academy name was changed to an `h1`. Screenshot: `screenshots/validation.png`.
