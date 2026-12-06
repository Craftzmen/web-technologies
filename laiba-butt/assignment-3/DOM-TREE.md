# DOM tree — course table

Laiba Butt · Roll 266

`renderTable` rebuilds the body of the course table. One row looks like this after Python for Beginners is drawn.

```
tbody#catalogue                      parent
└── tr                               child
    ├── td                           child of tr
    │   ├── strong
    │   │   └── "Python for Beginners"    text node
    │   └── div.muted
    │       └── category and description text
    ├── td                           sibling of the name cell
    │   └── "PKR 18000.00"
    ├── td                           sibling of the fee cell
    │   └── "Up to 8"
    └── td
        ├── input#qty-NA-01
        └── button "Add"
```

`tbody#catalogue` is the parent of each `tr`. Inside a row, the name cell and the fee cell are siblings. `"Python for Beginners"` is a text node under `strong`. The script creates these nodes with `createElement` and `textContent`. Search text from the user is not written with `innerHTML`.
