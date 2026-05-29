import argparse
import os
import sys
import json
from openai import OpenAI


API_KEY = os.getenv("OPENROUTER_API_KEY")
BASE_URL = os.getenv("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("-p", required=True)
    args = parser.parse_args()

    if not API_KEY:
        raise RuntimeError("OPENROUTER_API_KEY is not set")

    client = OpenAI(
        api_key=API_KEY,
        base_url=BASE_URL
    )

    tools = [
        {
            "type": "function",
            "function": {
                "name": "Read",
                "description": "Read file contents from filesystem",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "file_path": {
                            "type": "string"
                        }
                    },
                    "required": ["file_path"]
                }
            }
        }
    ]

    chat = client.chat.completions.create(
        model="anthropic/claude-haiku-4.5",
        messages=[
            {
                "role": "system",
                "content": "You MUST use Read tool when user asks for file contents."
            },
            {
                "role": "user",
                "content": args.p
            }
        ],
        tools=tools
    )

    message = chat.choices[0].message

    tool_calls = getattr(message, "tool_calls", None)

    # TOOL CASE
    if tool_calls and len(tool_calls) > 0:

        tool_call = tool_calls[0]

        function_name = tool_call.function.name
        arguments = json.loads(tool_call.function.arguments)

        if function_name == "Read":
            file_path = arguments["file_path"]

            with open(file_path, "r", encoding="utf-8") as f:
                sys.stdout.write(f.read())
                return

    # NORMAL CASE
    if message.content:
        sys.stdout.write(message.content)


if __name__ == "__main__":
    main()