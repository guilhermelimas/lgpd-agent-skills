from app import db

SCHEMAS = [
    {"name": "get_order", "description": "Order of this ticket", "parameters": {}},
    {"name": "search_help_center", "description": "Public help articles", "parameters": {"q": "string"}},
]


def get_order(ticket) -> dict:
    return db.one(
        """
        SELECT o.*, c.full_name, c.cpf, c.phone, a.street, a.number, a.postal_code
        FROM orders o
        JOIN customers c ON c.id = o.customer_id
        JOIN addresses a ON a.id = o.address_id
        WHERE o.id = %s
        """,
        (ticket.order_id,),
    )


def search_help_center(q: str) -> list[dict]:
    return db.all("SELECT title, body FROM help_articles WHERE published AND body ILIKE %s LIMIT 3", (f"%{q}%",))


def run(name: str, arguments: dict, ticket):
    if name == "get_order":
        return get_order(ticket)
    if name == "search_help_center":
        return search_help_center(**arguments)
    raise ValueError(name)
