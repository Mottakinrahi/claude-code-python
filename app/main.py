tools = [
    {
        "type": "function",
        "function": {
            "name": "Read",
            "description": "Use this tool to read the contents of a file from the filesystem. Always use this when user asks for file content.",
            "parameters": {
                "type": "object",
                "properties": {
                    "file_path": {
                        "type": "string",
                        "description": "Path of the file to read"
                    }
                },
                "required": ["file_path"]
            }
        }
    }
]