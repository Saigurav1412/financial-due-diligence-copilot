# Financial Due Diligence Copilot

Ask questions about a US public company's latest 10-K, or generate a due diligence report from it. The app downloads the filing from SEC EDGAR, indexes it locally, and uses Google Gemini to answer from the passages it retrieves.

There are two ways to use it: a Streamlit web app and a command-line menu.

> **Not investment advice.** Answers are AI-generated and can be wrong or incomplete. Check anything important against the original filing, and read the [known limitations](#known-limitations) first.

## Features

- **Automatic filing download:** search by company name or ticker and the app fetches the latest 10-K.
- **Question answering:** the prompt tells Gemini to use only the retrieved filing text.
- **Due diligence report:** ten sections, from executive summary to overall assessment. The web app can export it as Markdown or plain text.
- **Sources:** each answer lists the 10-K sections its context came from.
- **Local index:** a company is processed once, then reused from a ChromaDB database on your machine.

## How it works

```mermaid
flowchart LR
    A[Company name] --> B[SEC EDGAR<br/>latest 10-K]
    B --> C[Extract text]
    C --> D[Split by 10-K item<br/>and chunk]
    D --> E[Embed with<br/>MiniLM-L6-v2]
    E --> F[(ChromaDB)]
    Q[Question] --> G[Search by meaning<br/>and keywords]
    F --> G
    G --> H[Gemini 2.5 Flash]
    H --> I[Answer + sources]
```

Embeddings are computed on your machine. Your question and the retrieved passages are sent to the Gemini API.

## Setup

You need Python (tested with 3.13), about 2.5 GB of disk space for dependencies, and a [Gemini API key](https://aistudio.google.com/apikey).

1. Clone the repository and install the dependencies:

   ```bash
   git clone https://github.com/Saigurav1412/financial-due-diligence-copilot.git
   cd financial-due-diligence-copilot
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

2. Create a file named `.env` in the project root with your key. Git ignores this file.

   ```
   GEMINI_API_KEY=your-key-here
   ```

3. In `app/config.py`, replace the placeholder email in `USER_AGENT` with your own. The SEC asks automated tools to identify themselves. Take care not to commit your email if you don't want it public.

## Usage

Run both commands from the project root with the virtual environment active.

**Web app**

```bash
PYTHONPATH=. streamlit run streamlit/Home.py
```

Open **Chat** or **Due Diligence Report** from the sidebar, then load a company.

**Command line**

```bash
python -m app.main
```

The first run downloads the embedding model, and each new company takes a little time to index.

**Searching for a company:** enter a name or ticker. If several companies match, the app asks you to choose one.

## Configuration

Settings are in `app/config.py`:

| Setting | Default | Purpose |
| --- | --- | --- |
| `GEMINI_MODEL` | `gemini-2.5-flash` | Model that writes the answers |
| `EMBEDDING_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Model used for search |
| `CHUNK_SIZE` / `CHUNK_OVERLAP` | `250` / `40` | Chunk length and overlap, in tokens. The default embedding model reads at most 256. |
| `TOP_K` | `8` | Chunks retrieved per question |
| `REPORT_TOP_K` | `4` | Chunks retrieved for each of the report's topics |

After you change the chunk settings, each company is indexed again the next time you load it. If you change the embedding model, delete `data/vectors/` first.

## Project structure

```
app/
├── main.py        Command-line menu
├── config.py      Settings
├── ingestion/     Company lookup and 10-K download
├── parsing/       HTML to text, and splitting by 10-K item
├── rag/           Chunking, embeddings, ChromaDB, retrieval
├── llm/           Gemini prompts and calls
└── services/      Download, parse and index pipeline
streamlit/
├── Home.py        Web app entry point
├── pages/         Chat, Due Diligence Report, Settings
└── components/    Reusable interface pieces
```

Downloaded filings and the index are stored in `data/`, and logs in `logs/`. Git ignores both.

## Tests

```bash
python -m pytest
```

The tests use stand-ins for the SEC website and Gemini, so they need no API key. GitHub runs them on every pull request. They check that the app works, not how good Gemini's answers are.

## Known limitations

- **Figures need checking.** Search does not always find the right figure, especially for loosely worded questions, so use standard terms such as "net income" or "total assets". It can also return a segment figure instead of the company total, or a table row without its year or unit heading. Confirm numbers in the original filing.
- **Only the latest 10-K is used.** Other forms, such as 10-Q and 20-F, and earlier years are not supported.
- **Indexed companies don't refresh.** To pick up a newer 10-K, delete `data/vectors/` and load the company again. This clears the index for every company.
