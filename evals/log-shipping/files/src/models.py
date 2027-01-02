from typing import TypedDict


class Stop(TypedDict):
    order: int
    name: str
    phone: str
    address: str


class Delivery(TypedDict):
    id: str
    zone: str
    stops: list[Stop]
