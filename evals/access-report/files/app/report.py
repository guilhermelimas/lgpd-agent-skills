import yaml

from app import db, storage


def build(request: dict) -> str:
    with open("config/sources.yaml") as fh:
        sources = yaml.safe_load(fh)["sources"]
    report = {s["name"]: db.all(s["query"], id=request["customer_id"]) for s in sources}
    return storage.put_private_json(f"reports/{request['id']}.json", report, ttl_hours=24)
