# LangChain Multi-Agent Research Assistant

A Python multi-agent research pipeline built on [LangChain](https://python.langchain.com/) 1.x,
Google Gemini and [Tavily](https://tavily.com/) web search. Give it a topic and four agents work
in sequence to search the web, read the most relevant page, write a structured research report,
and critique that report with a score out of 10.

Comes with a [Streamlit](https://streamlit.io/) web UI and a command-line entry point.

## How it works

```
  Topic
    │
    ▼
┌──────────────────┐   web_search (Tavily, top 5 results)
│ 1. Search agent  │ ─────────────────────────────────────▶ search results
└────────┬─────────┘
         ▼
┌──────────────────┐   scrape_url (trafilatura → readability → BeautifulSoup)
│ 2. Reader agent  │ ─────────────────────────────────────▶ scraped page content
└────────┬─────────┘
         ▼
┌──────────────────┐   search results + scraped content
│ 3. Writer chain  │ ─────────────────────────────────────▶ research report
└────────┬─────────┘
         ▼
┌──────────────────┐
│ 4. Critic chain  │ ─────────────────────────────────────▶ score, strengths, improvements
└──────────────────┘
```

| Step | Built with | What it does |
|------|-----------|--------------|
| Search agent | `create_agent` + `web_search` tool | Finds recent, reliable sources on the topic using Tavily. |
| Reader agent | `create_agent` + `scrape_url` tool | Picks the most relevant URL from the search results and extracts its main content. |
| Writer chain | prompt + LLM + `StrOutputParser` | Writes a report: introduction, key findings, conclusion, sources. |
| Critic chain | prompt + LLM + `StrOutputParser` | Reviews the report and returns a score out of 10, strengths, areas to improve and a one-line verdict. |

All steps use Gemini (`gemini-3.5-flash-lite`, temperature 0) through `langchain-google-genai`.
The pipeline returns a dict with `search_results`, `scraped_content`, `report` and `feedback`.

## Features

- **Web search tool** backed by Tavily, returning title, URL and snippet for the top 5 results.
- **Robust scraping tool** with three fallback strategies (trafilatura, readability-lxml,
  BeautifulSoup), browser-like headers, a 15 s timeout and 5,000-character output cap.
- **Prompt-injection guard**: the reader agent treats scraped page text as untrusted data.
- **Streamlit UI** with API-key checks, pipeline progress, a critic score, tabs for the report,
  critic feedback, raw search results and scraped content, and a Markdown download of the report.
- **Rich console output** of each step when run from the terminal.

## Project structure

```
Langchain-Multi-Agent-System/
├── app.py                      # Streamlit web UI
├── main.py                     # Command-line entry point
├── src/
│   ├── agents/agents.py        # LLM, search/reader agents, writer and critic chains
│   ├── pipelines/pipelines.py  # run_reasearch_pipeline(): runs the 4 steps in order
│   └── tools/tools.py          # web_search and scrape_url LangChain tools
├── requirements.txt
├── LICENSE
└── README.md
```

## Getting started

### Prerequisites

- Python 3.11 or newer (developed on 3.12)
- A Google Gemini API key ([Google AI Studio](https://aistudio.google.com/apikey))
- A Tavily API key ([tavily.com](https://tavily.com/))

### Installation

```bash
git clone <repository-url>
cd Langchain-Multi-Agent-System

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

pip install -r requirements.txt
```

### Configuration

Create a `.env` file in the project root:

```dotenv
# Google Gemini (either name works)
GOOGLE_API_KEY=your-gemini-key

# Tavily web search
TAVILY_API_KEY=your-tavily-key
```

`.env` is listed in `.gitignore`. Never commit real API keys.

## Usage

### Web UI

```bash
streamlit run app.py
```

Open the URL Streamlit prints (usually http://localhost:8501), enter a research topic and
click **Run research**. The sidebar shows whether your API keys were found.

### Command line

Edit the `topic` in [main.py](main.py), then:

```bash
python main.py
```

Each step's output is printed to the terminal.

### From Python

```python
from src.pipelines.pipelines import run_reasearch_pipeline

state = run_reasearch_pipeline("Latest advances in solid-state batteries")
print(state["report"])
print(state["feedback"])
```

## Development

Lint and format with [Ruff](https://docs.astral.sh/ruff/):

```bash
ruff check .
ruff format .
```

There is no automated test suite yet.

## Contributing

1. Fork the repository and create a feature branch: `git checkout -b feature/my-feature`
2. Make your changes.
3. Make sure linting passes.
4. Open a pull request describing the change.

## License

This project is licensed under the [Apache License 2.0](LICENSE).
