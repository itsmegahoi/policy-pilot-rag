# PolicyPilot: HR Policy Assistant (RAG from scratch)

A retrieval-augmented question answering system over a company's HR policy documents.
Built step by step with LangChain, OpenAI embeddings and ChromaDB to understand how each RAG component works and where answers go wrong.

The documents are synthetic (a fictional company, Nimbus Analytics) and contain deliberate traps:
later **circulars override older policies**, but only from their effective date. A plain RAG pipeline
retrieves the old rule and answers with confidence. This project handles that case.

## How it works

![RAG architecture](docs/images/rag_architecture.png)

The current pipeline goes from retrieval straight to the prompt. Reranking is on the roadmap.

1. **Load and tag:** markdown files are loaded and tagged as `policy` or `circular`.
2. **Chunk:** each document is split at its headings, so every chunk is one complete section.
3. **Embed and store:** chunks are embedded with `text-embedding-3-small` and stored in a local Chroma index.
4. **Retrieve:** the top 5 chunks closest to the question are fetched.
5. **Label:** each circular chunk is marked `IN EFFECT` or `NOT YET EFFECTIVE` in code.
6. **Answer:** the model answers only from the labelled sources, cites them, and refuses when they don't contain the answer.

## Design decisions

- **Split by section, not by size.** The first version used fixed 500-character chunks. It separated a circular's heading and effective date from its rule. Splitting at headings keeps them together.
- **Document title and type are added to the text of each chunk.** The embedding model only sees text, so "5. Public holidays" would otherwise not say which policy it belongs to.
- **Date logic lives in code, not in the prompt.** With dates in the prompt, the model treated a circular effective on 1 April 2026 as upcoming when asked on 12 December 2026. Computing the status in Python and passing a label fixed this.
- **The index is rebuilt from scratch on every build,** so deleted sections never stay behind.
- **Loading fails loudly.** A file with no document type or no heading stops the build instead of being tagged as "unknown".

## Setup

Requires Python 3.10 or newer and [uv](https://docs.astral.sh/uv/).

```bash
uv sync
```

Create a `.env` file from `.env.example` and add your key:

```
OPENAI_API_KEY=sk-...
```

## Usage

Build the index (calls the OpenAI embeddings API, a fraction of a cent for this corpus) and ask a question:

```bash
uv run python -m rag_learning_01.cli --rebuild "Do unused sick leaves carry forward?"
```

Ask more questions using the saved index:

```bash
uv run python -m rag_learning_01.cli "How many days of paternity leave do I get?"
```

Test how the answer changes before a circular takes effect:

```bash
uv run python -m rag_learning_01.cli "Do unused sick leaves carry forward?" --today 2026-03-01
```

A step-by-step walkthrough with intermediate outputs is in `notebooks/RAG_Lab_HR_Policy_Assistant.ipynb`.

## Questions used for manual testing

| Question                                            | Expected behaviour                                       |
| --------------------------------------------------- | -------------------------------------------------------- |
| Do unused sick leaves carry forward?                | Yes, up to 6 days. The circular overrides the old policy |
| How many days of paternity leave do I get?          | 15 working days (circular), not 10                       |
| What is the daily meal allowance for Mumbai?        | Rs 1,500 (circular), not Rs 1,200                        |
| How many days a week do I need to be in the office? | Depends on location: Bengaluru 2 days, Pune 3 days       |
| What is the stock option vesting schedule?          | "I don't have that information in the HR documents."     |

## Tests

```bash
uv run pytest
```

The tests need no API key. They cover document loading and validation, chunking (including a regression test for the sick leave circular), effective-date labelling, prompt assembly with stub models, and index building with fake embeddings.

## Project structure

```
data/docs/                 Synthetic HR policies and 2026 circulars
src/rag_learning_01/
  config.py                Paths, model names and settings
  ingest.py                Load and tag documents
  chunking.py              Split by headings and prepare chunks
  index.py                 Build and open the Chroma index
  assistant.py             Circular status labels, prompt and answer generation
  cli.py                   Command line interface
tests/                     Unit tests
notebooks/                 Step-by-step walkthrough
```

## Limitations and roadmap

- No evaluation set yet. The next step is 15 to 20 questions with expected source chunks, measuring hit rate and MRR to compare chunking strategies.
- Retrieval always returns 5 chunks, even for unrelated questions. A similarity cutoff would add a second safeguard against answering from irrelevant text.
- Planned improvements, to be added only if the evaluation shows a benefit: hybrid keyword and vector search, a reranker.
- Planned: a small Streamlit demo, and a second phase using messy PDF documents.
