import json

from src.llm import call_llm
from src.tools.schemas import TOOLS
from src.tools.functions import (
    get_order_status,
    check_product_stock,
    get_delivery_date
)


TOOL_REGISTRY = {
    "get_order_status": get_order_status,
    "check_product_stock": check_product_stock,
    "get_delivery_date": get_delivery_date
}


SYSTEM_PROMPT = """
You are an e-commerce customer support agent.

You can help customers with:
- Order status
- Product availability
- Delivery dates

Select the correct tool based on the user query.
Call only one tool per request.
If required information is missing, ask for it.
Never invent business information.
Use the actual tool result to answer.
Keep responses short and professional.
"""


def run_agent(user_query: str):

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_query}
    ]

    response = call_llm(messages, TOOLS)

    if not response.tool_calls:
        return response.content

    tool_call = response.tool_calls[0]
    tool_name = tool_call.function.name
    arguments = json.loads(tool_call.function.arguments)

    print("Selected tool:", tool_name)
    print("Arguments:", arguments)

    if tool_name not in TOOL_REGISTRY:
        return "Unsupported tool."

    selected_tool = TOOL_REGISTRY[tool_name]
    result = selected_tool(**arguments)

    print("Tool result:", result)

    messages.append({
        "role": "assistant",
        "content": response.content,
        "tool_calls": [
            {
                "id": tool_call.id,
                "type": "function",
                "function": {
                    "name": tool_name,
                    "arguments": tool_call.function.arguments
                }
            }
        ]
    })

    messages.append({
        "role": "tool",
        "tool_call_id": tool_call.id,
        "content": json.dumps(result)
    })

    final_response = call_llm(messages, TOOLS)

    return final_response.content
