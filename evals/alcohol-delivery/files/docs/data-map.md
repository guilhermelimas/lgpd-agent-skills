# Checkout data

| Field | Required | Why | Kept |
| --- | --- | --- | --- |
| name, address, phone | yes | Deliver the order | 6 months after delivery |
| birth_date | only with alcohol in the cart | Sale to minors is forbidden by law (ECA, art. 81). The result of the check is kept, the date is not | Not stored |
| cpf | no | Customer may ask for CPF on the invoice | With the invoice, 5 years |
| delivery_note | no | Free text for the courier | 6 months after delivery |
