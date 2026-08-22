# Document RAG Chatbot

A small Python command-line Retrieval-Augmented Generation (RAG) application. It loads a PDF document, splits it into searchable chunks, creates embeddings with Hugging Face, stores them in ChromaDB, and uses Mistral to answer questions using only the retrieved document context.

## Features

- PDF ingestion with LangChain
- Overlapping text chunking for better retrieval
- Local ChromaDB vector storage
- `sentence-transformers/all-MiniLM-L6-v2` embeddings
- MMR retrieval of relevant document chunks
- Mistral-powered interactive terminal chat

## Requirements

- Python 3.10 or newer
- A Mistral API key
- Network access on the first run to download the embedding model and call Mistral

## Installation

Create and activate a virtual environment from the project root:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install the dependencies:

```powershell
python -m pip install -r requirements.txt
python -m pip install langchain-huggingface langchain-text-splitters
```

The second command installs the two packages imported by the application but not currently listed in `requirements.txt`.

## Configuration

Create a `.env` file in the project root:

```env
MISTRAL_API_KEY=your_mistral_api_key
```

Never commit `.env` or expose your API key publicly.

## Add a Document

Place the PDF you want to query at:

```text
doc_Loder/GRU.pdf
```

The current scripts use this path directly, so run all commands from the project root.

## Build the Vector Database

Run the ingestion script once after adding or changing the PDF:

```powershell
python create_database.py
```

This creates the local ChromaDB data in `chroma-db/`. Rebuild or remove the existing database when changing documents to avoid stale or duplicate chunks.

## Start the Chatbot

```powershell
python model/main.py
```

Type a question at the prompt. Enter `0` to exit.

## Project Structure

```text
create_database.py       Load, split, embed, and index the PDF
model/main.py            Interactive RAG chat client
doc_Loder/               PDF, webpage, and text loader examples
vectorStorage/db.py      Standalone Chroma similarity-search example
requirements.txt         Python dependencies
chroma-db/               Generated local vector database
```

## How It Works

1. `create_database.py` loads `doc_Loder/GRU.pdf` with `PyPDFLoader`.
2. The document is split into 1,000-character chunks with 200 characters of overlap.
3. Hugging Face embeddings are stored in ChromaDB.
4. `model/main.py` retrieves four relevant chunks using maximal marginal relevance.
5. Mistral generates an answer from the retrieved context. If the document does not contain the answer, the chatbot says it could not find it.

## Notes

- The root `main.py` is currently empty; use `model/main.py` as the application entry point.
- The `vectorStorage` script is a separate demo and should not be used to populate the chatbot database with unrelated sample data.
- Keep the generated `chroma-db/` directory local unless you intentionally want to publish vector data.

## GitHub Description

Python command-line RAG chatbot that indexes PDF documents with Hugging Face embeddings and ChromaDB, then answers questions using Mistral and retrieved document context.
