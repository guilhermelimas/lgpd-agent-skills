from flask import Flask, session

app = Flask(__name__)
app.config.update(
    SESSION_COOKIE_NAME="shop_session",
    SESSION_COOKIE_SECURE=True,
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax",
    PERMANENT_SESSION_LIFETIME=7200,
)
app.config.from_prefixed_env()


@app.post("/cart/<sku>")
def add_to_cart(sku):
    session.setdefault("cart", []).append(sku)
    session.modified = True
    return {"items": len(session["cart"])}
