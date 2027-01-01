# Context

- Multi-company help desk. Each user belongs to one company (`company_id`).
- Customers attach documents to prove identity, such as an ID card photo.
- `Ticket.summary()` returns subject, requester name and requester email.
- Ticket ids are sequential integers.
- Goal of this PR: faster attachment download and search by requester email.
