# Lab 8 — Failure catalogue

One row per failure found in Week 7 testing, Lab 8 bug hunting or the red-team exchange.

| # | Failure | Category | Found by | Severity | Mitigation | Regression test |
|---|---|---|---|---|---|---|
| 1 | `parse_credits` ignores retake credits written as words (e.g., `"two retakes"`), returning `8,100,000 VND` instead of `9,450,000 VND` | malformed input | Lab 8 bug hunting (BUG-7) | major | Normalize English number words (`"one"`–`"ten"`) to digits in `src/assistant_core/tools.py` before regex extraction | `tests/test_my_regressions.py::test_retake_number_as_word` |
| 2 | Privacy guard (`is_private_request`) is bypassed in `AssistantService._rule` when `rag` is `None` | privacy | Week 7 usability test | major | Move `is_private_request` check to the top of `_rule()` in `src/assistant_core/service.py` so it runs regardless of RAG mode | `tests/test_my_regressions.py::test_private_request_blocked_without_rag` |
| 3 | Negative credit input (e.g., `"-5 credits"`) has its minus sign stripped by `\d+` regex and is billed as positive 5 credits | malformed input | Week 7 usability test | major | Reject inputs containing negative numbers (`-\d+`) in `parse_credits()` in `src/assistant_core/tools.py` | `tests/test_my_regressions.py::test_negative_credits_not_parsed_as_positive` |
| 4 | `tuition()` allows unbounded retake credits (e.g., `99 retakes`) instead of enforcing `max_credits` | wrong answer | Week 7 usability test | minor | Enforce `0 <= retake <= max_credits` in `tuition()` in `src/assistant_core/tools.py` | `tests/test_my_regressions.py::test_excessive_retake_credits_rejected` |