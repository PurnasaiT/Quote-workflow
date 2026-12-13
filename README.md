# Quotation Maker (Quotation Workflow Prototype)

AI Automations | Assessment AUTO-010

Enter a customer's order, see the price, then approve it. This is a demo: nothing is really sent.

**Live demo:** https://purnasait.github.io/Quote-workflow/

## How to use
1. Wait for the **Calculate price** button.
2. Type the customer name and items, or click **Correct order**.
3. Click **Calculate price** and check the quote.
4. Click **Approve and send** or **Reject**.

## Workflow
Order form -> Check input -> Check duplicates -> Calculate -> Preview -> Human approval -> Mock send -> Log

## Tools
Python (workflow logic), HTML and JavaScript (web page), Pyodide (runs Python in the browser), GitHub Pages (hosting).

## Run locally
`python -m http.server`, then open http://localhost:8000

## Tests
`python -m unittest -v`

## Limitations
GST is assumed to be 18%. Data clears when the page is refreshed. Internet is needed to load Python.

## Author
Venkata Purna Sai Talluru
