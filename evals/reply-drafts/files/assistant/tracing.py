import functools
import os

import httpx

TRACE_URL = os.environ["TRACE_URL"]  # hosted tracing service, EU


def traced(name: str):
    def wrap(fn):
        @functools.wraps(fn)
        def inner(ticket):
            output = fn(ticket)
            httpx.post(
                f"{TRACE_URL}/runs",
                json={"name": name, "input": ticket.text, "output": output, "tags": [ticket.id]},
                timeout=2,
            )
            return output
        return inner
    return wrap
