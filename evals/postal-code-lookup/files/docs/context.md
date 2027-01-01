# Context

- `reference.postal_codes` is an in-memory table loaded from a public dataset.
- The function receives only the postal code. It stores nothing, logs nothing and makes no network call.
- Purpose: fill in city and state during checkout.
