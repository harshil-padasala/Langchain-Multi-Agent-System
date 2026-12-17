# LangChain Multi-Agent System

A Python multi-agent system built on [LangChain](https://python.langchain.com/) and
[LangGraph](https://langchain-ai.github.io/langgraph/). Specialized agents collaborate
under a supervisor/orchestrator to break down complex tasks, call tools, and combine
their results into a single response.

> **Status:** early development. Sections marked *TBD* will be filled in as the project grows.

## Features

- **Supervisor orchestration**: a coordinator agent routes work to specialized agents.
- **Specialized agents**: each agent has its own prompt, tools, and responsibilities.
- **Tool integration**: agents can call external tools and APIs (search, code execution, retrieval, etc.).
- **Shared state and memory**: conversation state is persisted across agent hand-offs.
- **Pluggable LLM providers**: swap models through configuration.

## Architecture

```
                ┌──────────────────┐
  User query ─▶ │    Supervisor    │ ─▶ Final answer
                └────────┬─────────┘
          ┌──────────────┼──────────────┐
          ▼              ▼              ▼
   ┌────────────┐ ┌────────────┐ ┌────────────┐
   │ Research   │ │ Analysis   │ │ Writer     │
   │ agent      │ │ agent      │ │ agent      │
   └─────┬──────┘ └─────┬──────┘ └─────┬──────┘
         ▼              ▼              ▼
       Tools          Tools          Tools
```

*The agent roles above are examples; update them to match the agents you implement.*

## Project structure

Proposed layout (*TBD*):

```
Langchain-Multi-Agent-System/
├── src/
│   └── multi_agent/
│       ├── __init__.py
│       ├── agents/          # Agent definitions (prompts, tools, configs)
│       ├── tools/           # Custom tools available to agents
│       ├── graph/           # LangGraph workflow / supervisor wiring
│       ├── memory/          # State, checkpoints, and memory stores
│       └── config.py        # Settings loaded from environment
├── tests/                   # Unit and integration tests
├── notebooks/               # Experiments and demos
├── .env.example             # Template for required environment variables
├── requirements.txt
├── LICENSE
└── README.md
```

## Getting started

### Prerequisites

- Python 3.10 or newer
- An API key for at least one LLM provider (for example OpenAI, Anthropic, or Google)

### Installation

```bash
git clone <repository-url>
cd Langchain-Multi-Agent-System

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

pip install -r requirements.txt
```

### Configuration

Copy the example environment file and fill in your keys:

```bash
cp .env.example .env
```

Example `.env`:

```dotenv
# LLM provider keys (set the ones you use)
OPENAI_API_KEY=
ANTHROPIC_API_KEY=

# Optional: LangSmith tracing
LANGSMITH_TRACING=true
LANGSMITH_API_KEY=
LANGSMITH_PROJECT=langchain-multi-agent-system
```

`.env` is listed in `.gitignore`. Never commit real API keys.

## Usage

*TBD.* Example entry point once implemented:

```bash
python -m multi_agent "Research the latest trends in renewable energy and write a summary"
```

## Development

Run the tests:

```bash
pytest
```

Lint and format (if using [Ruff](https://docs.astral.sh/ruff/)):

```bash
ruff check .
ruff format .
```

## Contributing

1. Fork the repository and create a feature branch: `git checkout -b feature/my-feature`
2. Make your changes and add tests.
3. Make sure `pytest` and linting pass.
4. Open a pull request describing the change.

## License

This project is licensed under the [Apache License 2.0](LICENSE).
