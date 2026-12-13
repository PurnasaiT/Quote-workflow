# Quotation Workflow Prototype

Calculates line items, shows a preview quote and needs human approval before a mock send.

**Live demo:** add your GitHub Pages URL here

## Run
- Web: open the live demo and wait for the "Run workflow" button.
- Local: `python -m http.server`, then open http://localhost:8000
- Tests: `python -m unittest -v`

## Files
- `workflow.py`: workflow logic
- `index.html`: web screen
- `test_workflow.py`: tests
- `events/`: three synthetic test events
- `logs/sample_run.json`: sample log
- `IMPLEMENTATION_NOTES.md`: notes
