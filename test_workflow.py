import json, unittest
from workflow import Workflow

GOOD = json.dumps({"event_id": "EVT-001", "customer": "Asha Traders",
                   "items": [{"name": "Keyboard", "qty": 2, "unit_price": 750}]})


class WorkflowTests(unittest.TestCase):
    def setUp(self):
        self.w = Workflow()

    def test_normal(self):
        r = self.w.submit(GOOD)
        self.assertEqual((r["status"], r["quote"]["total"]), ("preview", 1770.0))

    def test_invalid(self):
        bad = json.dumps({"event_id": "E2", "customer": "", "items": [{"name": "x", "qty": -1, "unit_price": 5}]})
        self.assertEqual(self.w.submit(bad)["status"], "rejected")

    def test_duplicate(self):
        self.w.submit(GOOD)
        self.assertEqual(self.w.submit(GOOD)["status"], "duplicate")
        self.assertEqual(len(self.w.quotes), 1)

    def test_retry_then_recover(self):
        self.w.submit(GOOD)
        self.assertEqual(self.w.decide("EVT-001", True, failures=3)["status"], "send_failed")
        self.assertEqual(self.w.decide("EVT-001", True)["status"], "sent_mock")
        self.assertEqual(self.w.decide("EVT-001", True)["status"], "blocked")

    def test_decline(self):
        self.w.submit(GOOD)
        self.assertEqual(self.w.decide("EVT-001", False)["status"], "declined")


if __name__ == "__main__":
    unittest.main()
