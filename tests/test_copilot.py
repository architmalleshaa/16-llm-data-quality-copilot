import json, pathlib, sys, unittest
from unittest.mock import patch
ROOT=pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT/"src"))
from dq_copilot.client import OpenAICompatibleClient
from dq_copilot.redaction import redact
from dq_copilot.validation import validate_triage

class FakeResponse:
    status_code=200
    def raise_for_status(self): pass
    def json(self): return {"choices":[{"message":{"content":json.dumps({"incident_id":"INC-1","category":"missingness","summary":"Missing IDs","evidence":["42"],"recommended_action":"quarantine","confidence":.9})}}]}

class CopilotTests(unittest.TestCase):
    def test_redacts_email_and_phone(self): self.assertEqual(redact("a@b.com 315-555-1212"),"[REDACTED_EMAIL] [REDACTED_PHONE]")
    def test_rejects_mismatched_incident(self):
        with self.assertRaises(ValueError): validate_triage({"incident_id":"wrong","category":"x","summary":"x","evidence":["x"],"recommended_action":"x","confidence":.5},"right")
    @patch("dq_copilot.client.httpx.post", return_value=FakeResponse())
    def test_provider_client_redacts_before_request(self, post):
        client=OpenAICompatibleClient("https://example.invalid/v1","secret","model")
        result=client.triage({"incident_id":"INC-1","sample":"a@b.com"})
        self.assertEqual(result["category"],"missingness")
        sent=post.call_args.kwargs["json"]["messages"][1]["content"]
        self.assertNotIn("a@b.com",sent); self.assertIn("[REDACTED_EMAIL]",sent)
    @patch("dq_copilot.client.time.sleep", return_value=None)
    @patch("dq_copilot.client.httpx.post")
    def test_retry_receipt_records_rate_limit_then_success(self, post, _sleep):
        limited=FakeResponse(); limited.status_code=429
        limited.raise_for_status=lambda: None
        ok=FakeResponse()
        post.side_effect=[limited,ok]
        client=OpenAICompatibleClient("https://example.invalid/v1","secret","model")
        result,receipt=client.triage_with_receipt({"incident_id":"INC-1","sample":"safe"})
        self.assertEqual(result["category"],"missingness")
        self.assertEqual([item["status_code"] for item in receipt["attempts"]],[429,200])


if __name__=="__main__": unittest.main()
