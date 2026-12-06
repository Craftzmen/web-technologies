# Design note

Abdullah Imran · Roll 398 · Section A · Horizon Trail

## Sketch of the three pages

Home. A sticky header carries the name and three links: Home, Planner, Booking request. Under that, a short introduction, one welcome button, and a sentence telling the reader to phone the desk if JavaScript is off. A row of three figures shows how many tours are listed, the lowest price, and the highest price.

Planner. The left side is the catalogue: a name search, a category list, a control that restores every tour, and one card per tour with a seat box and Add. The right side keeps the chosen rows, a Clear button, the quotation lines, and a budget box. Filtering must not wipe the right side.

Booking request. One column: name, email, age, date, a destination dropdown, two travel-style radios, three add-on checkboxes, comments with a live count, then Submit and Reset. A summary block appears under the form only after the checks pass.

## Record structure

One array, `catalogue`, of objects. Each object has `id`, `name`, `category`, `price`, `capacity`, and `description`. There are nine tours in Domestic, Regional, and International. The plan is a second array of objects: `id`, `name`, `category`, `price`, and `quantity`.

## Pseudocode

```
addItem(id, qty):
    record = find the catalogue object with this id
    limit = min(record.capacity, 10)
    existing = none
    i = 0
    while i < plan.length:
        if plan[i].id == id: existing = plan[i]
        i = i + 1
    desired = existing.quantity + qty if existing else qty
    if desired > limit: throw a message and stop
    if existing: existing.quantity = desired
    else: push a new object
    redraw the plan and the quotation

calculateQuotation(plan):
    subtotal = 0
    travellers = 0
    for each item in plan:
        subtotal = subtotal + price * quantity
        travellers = travellers + quantity
    discount = 0
    if distinct items >= 3:
        discount = subtotal * 0.13
    service = 0 if plan is empty else 260
    guide = 800 if travellers >= 6 else 0
    total = subtotal - discount + service + guide
    return those numbers
```

## Additional rule

Guide fee. A booking of six or more travellers is large enough to need its own guide, so the quotation adds PKR 800 once, after the service charge. A smaller party uses the guide already assigned to that departure and pays no guide fee. The fee is not the 13% discount and not the PKR 260 service charge. An empty plan pays PKR 0.00.
