---
paths: src/checkout/**
needs: Payments, Stock
---
Checkout

Turns a cart into an order. Promises that a price shown is the price charged.
