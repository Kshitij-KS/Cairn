---
paths: src/payments/**
---
The payment provider is slow on the first of the month, so a timeout there is not a failure.

We once cancelled 40 orders that had been paid. Ask for the charge's state before giving up on it.
