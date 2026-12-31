---
paths: src/checkout/**
needs: Payments, Stock, Accounts
---
Checkout

Turns a cart into an order. Promises that the price shown is the price charged.
