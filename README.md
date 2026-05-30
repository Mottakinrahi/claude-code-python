# Claude Code (Python)

My solution to the [Build Your Own Claude Code](https://codecrafters.io/challenges/claude-code) challenge on CodeCrafters.

## What it does

An LLM-powered coding assistant that runs an agent loop — the model can call tools until it has enough information to answer.

## Tools

| Tool | Description |
|------|-------------|
| `Read` | Read a file from disk |
| `Write` | Write/overwrite a file on disk |
| `Bash` | Execute a shell command |

## Usage

```sh
./your_program.sh -p "Delete the old readme file."
./your_program.sh -p "Read main.py and explain what it does"
./your_program.sh -p "Write a hello world to output.py"
```

## Setup

1. Install [uv](https://github.com/astral-sh/uv)
2. Set env vars:
```sh
   export OPENROUTER_API_KEY=your_key_here
```
3. Run:
```sh
   ./your_program.sh -p "your prompt"
```

```markdown
## How it works

```
user prompt
    ↓
LLM decides → tool call? → execute → feed result back → loop
                  ↓ no
              final answer → print → exit
```

## Submit

```sh
codecrafters submit
```
```


## How it works
