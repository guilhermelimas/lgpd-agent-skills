from app import consent
from app.web import app, current_user, request

NOTICE = "2"


@app.post("/account/offers")
def set_offers():
    decision = "granted" if request.json["enabled"] is True else "revoked"
    consent.record(current_user.id, "own_offers", decision, NOTICE, "web")
    return "", 204
