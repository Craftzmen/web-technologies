# Testing

Abdullah Imran · Roll 398 · Horizon Trail  
Checked in Chrome and in Playwright’s WebKit build. Dates use 6 December 2026 as “today”.

| # | Input / action | Expected | Actual | Result |
|---|----------------|----------|--------|--------|
| 1 | Open the planner, add nothing | All money values PKR 0.00, distinct 0 | Subtotal, discount, service, guide, and total all PKR 0.00 | Pass |
| 2 | Add Hunza Valley Week with 1, then add it again with 1 | One row, quantity increased, not a second row | One row, line cost PKR 90000.00 (2 × 45000) | Pass |
| 3 | Set Hunza seats to 10 (capacity 12, roll cap 10) | Accepted | Quantity stays 10, line cost PKR 450000.00 | Pass |
| 4 | Set Hunza seats to 11 | Rejected, previous quantity kept | Status: “Maximum for Hunza Valley Week is 10.” Quantity stays 10 | Pass |
| 5 | Hunza 1 + Skardu 1, then add Istanbul 1 | No discount at 2 distinct; 13% at 3 | Two tours: discount PKR 0.00, total PKR 97260.00. Three tours: subtotal PKR 282000.00, discount PKR 36660.00, total PKR 245600.00 | Pass |
| 6 | Remove Istanbul so only two tours remain | Discount returns to zero | Discount PKR 0.00, total PKR 97260.00, distinct 2 | Pass |
| 7 | Search `  hUnZa  ` while a plan exists | Hunza only; plan unchanged | One card, “Hunza Valley Week”. Plan still listed Hunza | Pass |
| 8 | Search `zzzz-no-tour` | Helpful empty message | “No tours match that search. Use Show all tours to restore the list.” | Pass |
| 9 | Budget equal to the manual-1 total 284750 | Exactly on budget | “Exactly on budget. PKR 0.00 remaining.” Class `exact` | Pass |
| 10 | Blank, `0`, `-5`, and `abc` | Blank, negative, and text invalid; zero is valid | Blank and `-5` / `abc` use class `invalid`. `0` is accepted and, against a 284750 total, reports over budget by PKR 284750.00 | Pass |
| 11 | Submit the form empty, then with spaces, age 66, and date 2020-01-01 | Errors beside the fields, no summary | Name, email, age, date, dropdown, radio, and checkbox errors shown. Past date: “That date is earlier than today.” Summary stays hidden | Pass |
| 12 | Valid request (age 65, date 2026-12-06, Long-haul, Independent, Travel insurance), then Reset | Summary, then a clean form | Summary lists the typed values. After Reset the summary is hidden, the count is `0 / 200`, and the error slots are empty | Pass |

Also checked: Kyoto Spring at 5 seats is accepted (capacity 5 is below the roll cap of 10). One more seat is refused. Search `hunza` plus category International shows the empty message and keeps the Kyoto row. Cancelling the Clear confirm leaves distinct count at 1. Show all tours restores nine cards without dropping the plan. The console listed no JavaScript errors after the scope fix.

## Manual quotations

Roll digit 8. Discount 13%. Service charge PKR 260. Guide fee PKR 800 from 6 travellers. Quantity cap is the smaller of capacity and 10.

**Quotation A.** Hunza × 2, Skardu × 1, Istanbul × 1.

- Subtotal = 45000×2 + 52000 + 185000 = 327000
- Distinct = 3, so discount = 327000 × 0.13 = 42510
- Travellers = 4, so guide fee = 0
- Total = 327000 − 42510 + 260 + 0 = 284750

Program: PKR 327000.00, PKR 42510.00, PKR 260.00, PKR 0.00, PKR 284750.00. Match.

**Quotation B.** Bali × 2, Rome × 2, Kyoto × 2.

- Subtotal = 275000×2 + 310000×2 + 340000×2 = 1850000
- Discount = 1850000 × 0.13 = 240500
- Travellers = 6, so guide fee = 800
- Total = 1850000 − 240500 + 260 + 800 = 1610560

Program: PKR 1850000.00, PKR 240500.00, PKR 260.00, PKR 800.00, PKR 1610560.00. Match.

## Browsers, narrow layout, console, HTML

Every case above was run in Google Chrome. At 390px the header wraps, the catalogue stacks above the quotation, and the seat box and Add button stay on the card. The console had no errors on the three pages. Safari opened `planner.html` (window title “Horizon Trail | Planner”). Safari’s setting “Allow JavaScript from Apple Events” is off, and Playwright’s WebKit and Firefox builds are not installed here, so the quotation buttons were not driven a second time. No Safari script error was visible on load.

W3C Nu Html Checker (`https://validator.w3.org/nu/`, file upload, JSON output) reported no errors and no warnings on `index.html`, `planner.html`, and `registration.html` after the brand was marked as `h1`. Screenshot: `screenshots/validation.png`.
