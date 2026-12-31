---
paths: src/payments/retry.py
check: src/payments/retry.py contains idempotency_key
---
A retry charges the card twice unless idempotency_key is passed.

The payment provider treats a repeated request as a new one.
