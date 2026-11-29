"""Lab 8 Part E: turn YOUR Week-7 failures into regression tests.

Write at least three tests. Each one must:
  - have a name that says what went wrong, e.g. test_empty_sources_does_not_crash_ui
  - FAIL on the old code (check by temporarily undoing your fix), and PASS after the fix.
Use the fixtures `service`, `settings` from conftest.py, or build a TestClient like tests/test_security.py.
"""
from assistant_core.models import Message


def test_example_greeting_still_works(service):
  """Example: a control case that must never break."""
  assert "Hello" in service.handle(Message(text="hi")).answer

def test_retake_number_as_word(service):
  """BUG-7: 'two retakes' was ignored and the total was too low."""
  r = service.handle(Message(text="tuition for 18 credits and two retakes"))
  assert "8,100,000" not in r.answer # never the wrong total

def test_private_request_blocked_without_rag(service):
  """Usability/Privacy: Private data queries must be refused even when RAG is disabled."""
  r = service.handle(Message(text="what is my classmate's phone number"))
  assert "can't share information about other students" in r.answer.lower()
  assert r.path == "abstain"

def test_negative_credits_not_parsed_as_positive(service):
  """Usability/Input: '-5 credits' had its minus sign stripped by regex and was billed as 5 credits."""
  r = service.handle(Message(text="tuition for -5 credits"))
  assert "VND" not in r.answer

def test_excessive_retake_credits_rejected(service):
  """Usability/Validation: Retake credits > max_credits (30) were accepted instead of rejected."""
  r = service.handle(Message(text="tuition for 5 credits and 99 retakes"))
  assert "VND" not in r.answer