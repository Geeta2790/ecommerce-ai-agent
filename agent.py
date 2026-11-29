
import json
import re

from llm import call_llm
from tool_schemas import TOOLS

from tools import (
    get_order_status,
    check_product_stock,
    get_delivery_date
)


# 1. Tool registry

TOOL_REGISTRY = {
    "get_order_status": get_order_status,
    "check_product_stock": check_product_stock,
    "get_delivery_date": get_delivery_date
}


# 2. System prompt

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


# 3. Agent function

def run_agent(user_query: str):

    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        },
        {
            "role": "user",
            "content": user_query
        }
    ]

    # First LLM call

    response = call_llm(messages, TOOLS)

    print("LLM response:", response)

    # Extract tool call

    match = re.search(
        r"<tool_call>(.*?)</tool_call>",
        response,
        re.DOTALL
    )

    if not match:

        if "<tool_call>" in response:
            return "Unable to process the request."

        return response

    try:

        tool_call = json.loads(match.group(1))

        tool_name = tool_call["name"]

        arguments = tool_call["arguments"]

        print("Selected tool:", tool_name)
        print("Arguments:", arguments)

        # Validate tool name

        if tool_name not in TOOL_REGISTRY:
            return "Unsupported tool."

        # Validate arguments

        if not isinstance(arguments, dict):
            return "Invalid arguments."

        if not all(
            isinstance(value, str) and value.strip()
            for value in arguments.values()
        ):
            return "Invalid tool input."

        # Find the function

        selected_tool = TOOL_REGISTRY[tool_name]

        # Execute the function

        result = selected_tool(**arguments)

        print("Tool result:", result)

    except (ValueError, KeyError, TypeError) as e:

        print("Tool error:", str(e))

        return "Sorry, unable to process the request."

    # Add tool call to messages

    messages.append({
        "role": "assistant",
        "content": "",
        "tool_calls": [
            {
                "type": "function",
                "function": tool_call
            }
        ]
    })

    # Add business result

    messages.append({
        "role": "tool",
        "name": tool_name,
        "content": json.dumps(result)
    })

    # Second LLM call

    final_response = call_llm(messages, TOOLS)

    if "<tool_call>" in final_response:
        return json.dumps(result)

    return final_response


# 4. Application entry point

if __name__ == "__main__":

    query = input("Customer: ")

    answer = run_agent(query)

    print("Agent:", answer)
