# Design note

Laiba Butt · Roll 266 · Section A · Northline Academy

## Sketch of the three pages

Home. A teal bar with Home, Course planner, and Registration. A short description of evening certificates, short courses, and weekend workshops. One welcome button. A note that the office can price a plan by email if JavaScript is off. Three figures: how many courses, the lowest fee, and the highest fee.

Planner. A search box and a category menu above a table of courses. Each row has a places box and Add. Beside the table, the chosen courses, Clear, the quotation, and a budget field. The table may be filtered without losing the selection.

Registration. Name, email, age, start date, a track dropdown, two study-time radios, three support checkboxes, comments with a counter, Submit and Reset. The summary sits under the form and appears only when every check passes.

## Record structure

`catalogue` is one array of objects. Fields: `id`, `name`, `category`, `price`, `capacity`, `description`. Nine courses across Certificate, Workshop, and Short course. A selected row stores `id`, `name`, `category`, `price`, and `quantity`.

## Pseudocode

```
addCourse(id, places):
    course = find catalogue id
    limit = min(course.capacity, 8)
    existing = none
    cursor = 0
    while cursor < selection.length:
        if selection[cursor].id == id: existing = selection[cursor]
        cursor = cursor + 1
    desired = existing.quantity + places if existing else places
    if desired > limit: throw
    else update the row or push a new object
    redraw the table selection and the fee

quoteSelection(items):
    subtotal = 0
    for each item:
        subtotal = subtotal + price * quantity
    discount = 0
    if distinct >= 3: discount = subtotal * 0.11
    service = 0 if empty else 220
    materials = 500 if any item is a Workshop, else 0
    if empty: materials = 0
    total = subtotal - discount + service + materials
```

## Additional rule

Materials fee. Workshops use printed kits and boards that a certificate class does not, so any plan that includes at least one Workshop adds PKR 500 once. The fee does not depend on how many workshop places were booked. It is separate from the 11% discount and from the PKR 220 service charge. An empty plan, or a plan with the last workshop removed, pays PKR 0.00 for materials.
