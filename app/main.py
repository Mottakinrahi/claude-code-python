import argparse
import os
import sys
import json
from openai import OpenAI


API_KEY = os.getenv("OPENROUTER_API_KEY")
BASE_URL = os.getenv("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1")

import os

def call_tool(name, arguments):
    if name == "Read":
        file_path = arguments["file_path"]
        file_path = os.path.normpath(file_path)

        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()

    if name == "Write":
        file_path = arguments["file_path"]
        file_path = os.path.normpath(file_path)

        content = arguments["content"]

        os.makedirs(os.path.dirname(file_path), exist_ok=True)

        with open(file_path, "w", encoding="utf-8") as f:
            f.write(content)

        return "File written successfully"

    return ""


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("-p", required=True)
    args = parser.parse_args()

    if not API_KEY:
        raise RuntimeError("OPENROUTER_API_KEY is not set")

    client = OpenAI(api_key=API_KEY, base_url=BASE_URL)

    tools = [
        {
            "type": "function",
            "function": {
                "name": "Read",
                "description": "Read file contents from disk",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "file_path": {"type": "string"}
                    },
                    "required": ["file_path"]
                }
            }
        },
        {
            "type": "function",
            "function": {
                "name": "Write",
                "description": "Write content to a file",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "file_path": {"type": "string"},
                        "content": {"type": "string"}
                    },
                    "required": ["file_path", "content"]
                }
            }
        }
    ]

    messages = [
        {"role": "user", "content": args.p}
    ]

    while True:

        response = client.chat.completions.create(
            model="anthropic/claude-haiku-4.5",
            messages=messages,
            tools=tools
        )

        message = response.choices[0].message

        # add assistant response to memory
        messages.append(message)

        tool_calls = getattr(message, "tool_calls", None)

        # STOP CONDITION → final answer
        if not tool_calls:
            print(message.content or "")
            return

        # EXECUTE ALL TOOL CALLS
        for tool_call in tool_calls:

            name = tool_call.function.name
            arguments = json.loads(tool_call.function.arguments)

            result = call_tool(name, arguments)

            # add tool result back to conversation
            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": result
            })


if __name__ == "__main__":
    main()