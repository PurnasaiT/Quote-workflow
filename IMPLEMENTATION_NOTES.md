# Implementation Notes: Quotation Workflow (AUTO-010)

## Approach
Trigger (order form submitted) -> Validate -> Deduplicate -> Calculate -> Preview -> Human approval -> Mock send -> Log

## Tools
Python (standard library only) for all workflow logic. HTML and JavaScript for the screen.
Pyodide 0.27.7 runs the Python file in the browser, so it can be hosted on GitHub Pages with no server.
The form (a manual trigger) replaces a webhook, as the assignment's equivalent variants allow.

## Input schema
| Field | Rule |
|---|---|
| event_id | non-empty text |
| customer | non-empty text |
| items | non-empty list |
| items[].name | required |
| items[].qty | positive whole number |
| items[].unit_price | number, 0 or more |

## Calculation
Line total = qty x unit_price. GST is assumed to be 18% on the subtotal.

## Key features
- Invalid events are rejected with reasons.
- A repeated event returns the existing quote; the same ID with different content is rejected.
- Nothing is sent without approval.
- A failed send is tried 3 times at most, then logged; it can be approved again to recover.
- The send is a mock: no real external action and no secrets.

## Limitations
Data and logs are held in memory and clear when the page is refreshed. logs/sample_run.json is a saved sample.
