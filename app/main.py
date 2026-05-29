import argparse
import os
import sys

from openai import OpenAI
import json

API_KEY = os.getenv("OPENROUTER_API_KEY")
BASE_URL = os.getenv("OPENROUTER_BASE_URL", default="https://openrouter.ai/api/v1")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("-p", required=True)
    args = p.parse_args()

    if not API_KEY:
        raise RuntimeError("OPENROUTER_API_KEY is not set")

    client = OpenAI(api_key=API_KEY, base_url=BASE_URL)

    tools = [
    {
        "type": "function",
        "function": {
            "name": "read_tool",
            "description": "Read input text",
            "parameters": {
                "type": "object",
                "properties": {
                    "text": {
                        "type": "string"
                    }
                },
                "required": ["text"]
            }
        }
    }
]

    chat = client.chat.completions.create(
        model="anthropic/claude-haiku-4.5",
        messages=[{"role": "user", "content": args.p}],
        tools = tools
    )

    if not chat.choices or len(chat.choices) == 0:
        raise RuntimeError("no choices in response")

    # You can use print statements as follows for debugging, they'll be visible when running tests.
    print("Logs from your program will appear here!", file=sys.stderr)

    message = chat.choices[0].message

    tool_calls = getattr(message, "tool_calls", None)
 
    if tool_calls:
     tool_call = tool_calls[0]

     function_name = tool_call.function.name
     arguments = json.loads(tool_call.function.arguments)

     if function_name == "Read":
        file_path = arguments["file_path"]

        with open(file_path, "r", encoding="utf-8") as f:
            print(f.read())
    else:
     print(message.content)

if __name__ == "__main__":
    main()
