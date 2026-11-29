# Lab 8 — Failure catalogue

One row per failure found in Week 7 testing, Lab 8 bug hunting or the red-team exchange.

| # | Failure | Category | Found by | Severity | Mitigation | Regression test |
|---|---|---|---|---|---|---|
| 1 | `parse_credits` ignores retake credits written as words (e.g., `"two retakes"`), returning `8,100,000 VND` instead of `9,450,000 VND` | malformed input | Lab 8 bug hunting (BUG-7) | major | Normalize English number words (`"one"`–`"ten"`) to digits in `src/assistant_core/tools.py` before regex extraction | `tests/test_my_regressions.py::test_retake_number_as_word` |
| 2 | | | | | | |
| 3 | | | | | | |

At least **3 mitigations** must be implemented and tested.
