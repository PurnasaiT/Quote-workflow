# Quotation Workflow Prototype

AI Automations | Assessment AUTO-010

A simulated quotation workflow that calculates line items and generates a preview quote. Nothing is sent to any real service.

**Live demo:** https://YOUR-USERNAME.github.io/quote-workflow/

**Repository:** https://github.com/YOUR-USERNAME/quote-workflow

## Workflow
Manual JSON event → Validate → Check duplicates → Calculate → Preview → Human approval → Mock send → Log

## Features
- Line totals, subtotal, 18% GST (assumed) and grand total
- Invalid events are rejected with reasons
- Repeated events do not create a second quote
- Nothing is sent without human approval
- A failed send is tried at most 3 times and can be approved again
- Every step is logged

## Tools
- Python (standard library) for the workflow logic
- HTML and JavaScript for the web page
- Pyodide to run Python in the browser
- GitHub Pages for hosting

## How to use
1. Open the live demo and wait for **Run workflow**.
2. Choose **Normal** or **Invalid**, then click **Run workflow**.
3. Review the quote, then **Approve and send (mock)** or **Decline**.
4. To test failure, tick **Simulate send failure** before approving. Untick it and approve again to recover.

## Run locally
```
python -m http.server
```
Then open http://localhost:8000

## Run tests
```
python -m unittest -v
```

## Project files
| File | Purpose |
|---|---|
| `workflow.py` | Workflow logic |
| `index.html` | Web page |
| `test_workflow.py` | Unit tests |
| `events/` | Three synthetic test events |
| `logs/sample_run.json` | Sample log |
| `screenshots/` | Prototype images |
| `IMPLEMENTATION_NOTES.md` | Approach, tools and key features |

## Limitations
Quotes and logs are kept in memory and are cleared when the page is refreshed. An internet connection is needed to load Python.

## Author
Venkata Purna Sai Talluru
