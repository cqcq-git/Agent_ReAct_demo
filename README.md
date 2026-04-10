# agent-demo

A small Python demo project for a ReAct-style agent and prompt template.

## Project structure

- `agent.py` - main agent implementation using OpenAI, click, and dotenv.
- `prompt_template.py` - system prompt template for the agent, formatted with XML-style tags.
- `main.py` - simple entry script that prints a test greeting.
- `pyproject.toml` - project metadata and dependencies.

## Dependencies

This project requires Python 3.12 or newer and uses `uv` for virtual environment and dependency management.

Create a venv and install dependencies with `uv`:

```bash
uv venv
uv add click openai python-dotenv ipykernel
```

## Usage

Run the simple test script with `uv`:

```bash
uv run main.py
```

Run the agent with `uv` and a project directory path:

```bash
uv run agent.py .
```

The agent script will prompt for a task and then use the tools defined in `agent.py`.

## Notes

- `agent.py` loads `OPENROUTER_API_KEY` from the environment using `.env`.
- `prompt_template.py` defines the template used to format agent prompts.
- `main.py` is currently a placeholder demonstration entrypoint.
