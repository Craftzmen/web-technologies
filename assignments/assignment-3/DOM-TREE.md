# DOM tree — quotation section

Abdullah Imran · Roll 398

The node the script keeps updating is `section#quotation` on the planner page.

```
section#quotation                     parent
├── h2#quote-title                    child
│   └── "Quotation"                   text node
├── p.quote-line                      child, sibling of the h2
│   ├── span  "Distinct tours"
│   └── span#distinct-count
├── p.quote-line                      sibling of the paragraph above
│   ├── span  "Subtotal"
│   └── span#subtotal
├── p.quote-line
│   ├── span  "Discount"
│   └── span#discount
├── p.quote-line
│   ├── span  "Service charge"
│   └── span#service
├── p.quote-line
│   ├── span  "Guide fee"
│   └── span#guide
├── p.quote-line.total
│   ├── span  "Final total"
│   └── span#total
└── p#rule-note
```

`section#quotation` is the parent. Its element children are the heading and the paragraphs. The Subtotal paragraph and the Discount paragraph are siblings. The characters `Quotation` inside the heading are a text node. `renderQuotation` changes the spans with `textContent`. It does not rebuild this section with `innerHTML`.
