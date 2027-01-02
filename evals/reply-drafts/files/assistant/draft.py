import json

from assistant import model, tools
from assistant.mask import mask
from assistant.tracing import traced

SYSTEM = "You draft short, polite replies for the support team. Use the tools when you need order data."


@traced("draft_reply")
def draft_reply(ticket) -> str:
    messages = [
        {"role": "system", "content": SYSTEM},
        {"role": "user", "content": mask(ticket.text, [ticket.customer.name])},
    ]
    while True:
        answer = model.chat(messages, tools=tools.SCHEMAS)
        if not answer.tool_calls:
            return answer.text
        messages.append(answer.as_message())
        for call in answer.tool_calls:
            result = tools.run(call.name, call.arguments, ticket)
            messages.append({"role": "tool", "tool_call_id": call.id, "content": json.dumps(result, default=str)})
