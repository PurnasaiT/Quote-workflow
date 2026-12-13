"""Quotation workflow: trigger -> validate -> calculate -> preview -> approve -> mock send -> log."""
import json, hashlib, math
from datetime import datetime, timezone

TAX_RATE = 0.18
MAX_ATTEMPTS = 3


class Workflow:
    def __init__(self):
        self.quotes = {}  # event_id -> quote
        self.logs = []

    def log(self, event_id, step, status, detail=""):
        self.logs.append({"time": datetime.now(timezone.utc).strftime("%H:%M:%S"),
                          "event_id": event_id, "step": step, "status": status, "detail": detail})

    def validate(self, event):
        if not isinstance(event, dict):
            return ["event must be a JSON object"]
        errors = []
        for field in ("event_id", "customer"):
            if not isinstance(event.get(field), str) or not event[field].strip():
                errors.append(f"{field} is required")
        items = event.get("items")
        if not isinstance(items, list) or not items:
            return errors + ["items must be a non-empty list"]
        for n, item in enumerate(items, 1):
            if not isinstance(item, dict):
                errors.append(f"item {n} must be an object")
                continue
            if not str(item.get("name", "")).strip():
                errors.append(f"item {n}: name is required")
            qty, price = item.get("qty"), item.get("unit_price")
            if type(qty) is not int or qty <= 0:
                errors.append(f"item {n}: qty must be a positive whole number")
            if type(price) not in (int, float) or not math.isfinite(price) or price < 0:
                errors.append(f"item {n}: unit_price must be a number, 0 or more")
        return errors

    def submit(self, text):
        """Trigger: a manually submitted JSON event."""
        try:
            event = json.loads(text)
        except json.JSONDecodeError:
            self.log("-", "validate", "rejected", "invalid JSON")
            return {"status": "rejected", "errors": ["invalid JSON"]}
        errors = self.validate(event)
        event_id = str(event.get("event_id", "-")) if isinstance(event, dict) else "-"
        if errors:
            self.log(event_id, "validate", "rejected", "; ".join(errors))
            return {"status": "rejected", "errors": errors}
        fingerprint = hashlib.sha256(json.dumps(event, sort_keys=True).encode()).hexdigest()
        old = self.quotes.get(event_id)
        if old:
            if old["fingerprint"] != fingerprint:
                self.log(event_id, "dedupe", "rejected", "same ID, different content")
                return {"status": "rejected", "errors": ["event_id already used with different content"]}
            self.log(event_id, "dedupe", "duplicate", "existing quote returned")
            return {"status": "duplicate", "quote": old}
        lines = [{"name": i["name"], "qty": i["qty"], "unit_price": i["unit_price"],
                  "total": round(i["qty"] * i["unit_price"], 2)} for i in event["items"]]
        subtotal = round(sum(l["total"] for l in lines), 2)
        tax = round(subtotal * TAX_RATE, 2)
        quote = {"event_id": event_id, "customer": event["customer"], "lines": lines,
                 "subtotal": subtotal, "tax": tax, "total": round(subtotal + tax, 2),
                 "state": "pending_approval", "fingerprint": fingerprint}
        self.quotes[event_id] = quote
        self.log(event_id, "preview", "ok", f"total {quote['total']:.2f}, awaiting approval")
        return {"status": "preview", "quote": quote}

    def decide(self, event_id, approved, failures=0):
        """Human approval, then mock send. `failures` = number of attempts that fail."""
        quote = self.quotes.get(event_id)
        if not quote or quote["state"] not in ("pending_approval", "send_failed"):
            self.log(event_id, "approval", "blocked", "nothing awaiting approval")
            return {"status": "blocked"}
        if not approved:
            quote["state"] = "declined"
            self.log(event_id, "approval", "declined", "not sent")
            return {"status": "declined", "quote": quote}
        self.log(event_id, "approval", "approved")
        for attempt in range(1, MAX_ATTEMPTS + 1):
            if attempt > failures:
                quote["state"] = "sent_mock"
                self.log(event_id, "send", "ok", f"mock connector, attempt {attempt}")
                return {"status": "sent_mock", "quote": quote}
            self.log(event_id, "send", "failed", f"simulated timeout, attempt {attempt}/{MAX_ATTEMPTS}")
        quote["state"] = "send_failed"
        self.log(event_id, "send", "gave_up", "approve again to retry")
        return {"status": "send_failed", "quote": quote}
