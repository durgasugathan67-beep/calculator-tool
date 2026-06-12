# LangChain Calculator Agent

This is a minimal example of a LangChain agent that can call a simple calculator tool.

Setup

1. Create a virtual environment and install dependencies:

```bash
python -m venv .venv
source .venv/bin/activate   # or .venv\Scripts\activate on Windows
pip install -r requirements.txt
```

2. Set your OpenAI API key in the environment:

```bash
export OPENAI_API_KEY=your_key_here   # on Windows PowerShell: $env:OPENAI_API_KEY = "your_key"
```

Run

```bash
python agent.py
```

Ask math questions like:

- "What is 12 * (3 + 4)?"
- "Calculate 2**10 + 5"

The agent will use the `calculator` tool when appropriate.
# Simple LangChain calculator agent

This example shows a minimal LangChain agent that can call a safe Python calculator tool.

Setup

- Create a virtual environment (optional) and install dependencies:

```bash
python -m venv .venv
source .venv/Scripts/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

- Set your OpenAI API key:

```bash
export OPENAI_API_KEY="sk-..."   # Windows PowerShell: $env:OPENAI_API_KEY = 'sk-...'
```

Run

```bash
python run_agent.py
```

Examples

Try inputs like:

- `2 + 2`
- `23 * (4 + 5)`
- `2**8 - 5`

Notes

- The calculator uses Python's AST to safely evaluate numeric expressions (no names, no function calls).
- This is a minimal starting point — adapt `calculator_tool.tools.calculator` as needed.
