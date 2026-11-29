import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

MODEL_NAME = "gpt-4o-mini"


def call_llm(messages, tools=None):

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=messages,
        tools=tools,
        temperature=0
    )

    return response.choices[0].message


if __name__ == "__main__":

    messages = [
        {
            "role": "user",
            "content": "What is an AI agent? Explain in one line."
        }
    ]

    print(call_llm(messages).content)
