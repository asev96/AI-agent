# AI Code Assistant

A CLI-based AI coding agent built in Python. It uses an OpenAI-compatible API (via OpenRouter) with tool-calling in an agentic feedback loop to inspect, read, modify, and execute files within a sandboxed working directory.

## Features

- **Agentic Loop**: Iteratively calls the LLM, executes requested tools, and feeds results back into the conversation history until a final response is produced (with a configurable iteration limit).
- **Sandboxed File Operations**: All file operations are restricted to the target working directory (`calculator/`).
- **Available Tools**:
  - `get_files_info`: Lists files and directories along with their sizes.
  - `get_file_content`: Reads the contents of a file.
  - `write_file`: Creates or overwrites a file with new content.
  - `run_python_file`: Executes a Python script and returns its output.
- **Verbose Mode**: Optionally displays prompt/response token usage and tool execution results.

## Prerequisites

- Python 3.13+
- [uv](https://docs.astral.sh/uv/) (Python package and project manager)
- An [OpenRouter](https://openrouter.ai/) API key

## Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/<your-username>/<your-repo-name>.git
   cd <your-repo-name>
   ```

2. Install dependencies:

   ```bash
   uv sync
   ```

3. Create a `.env` file in the project root and add your API key:

   ```env
   OPENROUTER_API_KEY=your_api_key_here
   ```

## Usage

Run the agent with a prompt:

```bash
uv run main.py "How does the calculator render results to the console?"
```

Enable `--verbose` to inspect token usage and tool outputs:

```bash
uv run main.py "Fix the bug in the calculator" --verbose
```

## Project Structure

```text
.
├── main.py                # CLI entry point and agent loop
├── call_function.py       # Tool definitions and dispatch logic
├── prompts.py             # System prompt instructions
├── config.py              # Configuration constants (e.g., MAX_ITERS)
├── functions/             # Tool implementations
│   ├── get_files_info.py
│   ├── get_file_content.py
│   ├── write_file.py
│   └── run_python_file.py
└── calculator/            # Sample project used as the agent's workspace
```

## Disclaimer

This project executes LLM-generated code and file modifications locally. Even with directory sandboxing, use caution when running it on important files or outside of a controlled environment.
