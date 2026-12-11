# DocuMind – Document Q&A Assistant Using RAG

A local Retrieval-Augmented Generation (RAG) demonstration. Upload text-based PDF documents, extract and chunk the text, create embeddings using Sentence Transformers, store those vectors in ChromaDB, retrieve relevant passages, and generate a grounded answer with a local Ollama model.

## Technology

- Python 3.11 (recommended for this setup)
- Streamlit
- PyPDF
- Sentence Transformers: `all-MiniLM-L6-v2`
- ChromaDB (persistent local database)
- Ollama: `llama3.2:3b`

## 1. Prerequisites

Install:

1. Python 3.11 from https://www.python.org/downloads/
2. Visual Studio Code from https://code.visualstudio.com/
3. Git from https://git-scm.com/downloads
4. Ollama from https://ollama.com/download

During Python installation on Windows, enable **Add Python to PATH**.

## 2. Open the project

Open this folder in VS Code. Open **Terminal → New Terminal**. Ensure the terminal is PowerShell and its current folder is this project folder.

## 3. Create and activate a virtual environment

```powershell
py -3.11 -m venv .venv
.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run this in the same terminal, then activate again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

## 4. Install Python packages

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

The first installation may take time because the embedding library installs machine-learning dependencies.

## 5. Download and test the local language model

Open a second PowerShell terminal and run:

```powershell
ollama pull llama3.2:3b
ollama run llama3.2:3b
```

Ask it a simple question. After it responds, type `/bye` to exit the interactive model. Keep Ollama running in the background. The application calls its local HTTP API at `http://localhost:11434`.

If your computer struggles with the 3B model, install the smaller model:

```powershell
ollama pull llama3.2:1b
```

Then change `OLLAMA_MODEL = "llama3.2:3b"` to `OLLAMA_MODEL = "llama3.2:1b"` in `rag/rag_pipeline.py`.

## 6. Run the application

Return to the project terminal (with `.venv` activated):

```powershell
python -m streamlit run app.py
```

Streamlit opens the application in your browser, usually at `http://localhost:8501`.

## 7. Use the application

For a first test, use the five fictional demonstration PDFs in `sample_documents/`. They are synthetic test data, not real company policies.

1. In the left sidebar, select one or more text-based PDF files.
2. Click **Process uploaded PDFs**.
3. Wait for the success message and check the number of stored text chunks.
4. Enter a question in the chat box at the bottom.
5. Read the answer and expand **View retrieved source passages** to inspect the source document and page number.
6. Ask a question whose answer is not in the PDFs. The assistant should say the information is unavailable.

The included demonstration PDFs let you test the complete flow immediately. For a final academic submission, consider using a set of relevant public documents and update the evaluation answers accordingly. The vector database is saved locally in `chroma_db/`. Reopening the app does not require re-indexing the same PDF content. Do not upload confidential company documents to a public repository.

## Project structure

```text
DocuMind-RAG/
├── app.py
├── rag/
│   ├── __init__.py
│   ├── document_loader.py
│   ├── text_chunker.py
│   ├── embeddings.py
│   ├── vector_store.py
│   └── rag_pipeline.py
├── evaluation/
│   └── test_questions.json
├── sample_documents/
├── requirements.txt
├── .gitignore
└── README.md
```

## Troubleshooting

- **`py` or `python` is not recognized:** reinstall Python and select **Add Python to PATH**, then restart VS Code.
- **Activation is blocked:** use the process-scoped PowerShell command in Step 3.
- **Ollama connection refused:** open a separate terminal and run `ollama serve`; if it says the server is already running, leave it alone.
- **Model not found:** run `ollama pull llama3.2:3b` and check the spelling in `rag/rag_pipeline.py`.
- **PDF has no text:** the PDF is probably scanned. Use a text-selectable PDF; OCR is not part of this version.
- **The first run is slow:** the embedding model downloads the first time and is cached for later runs.
- **Duplicate document skipped:** the app recognises identical PDF content and avoids indexing it twice.

## Evaluation

Use `evaluation/test_questions.json` as a starting point. Replace the placeholder expected answers and filenames with facts from your own uploaded PDFs. Test 10–15 questions, including at least two questions that cannot be answered from the uploaded documents. Record whether the retrieved source and answer are correct.

## Important limitations

- This is a local prototype, not a production enterprise system.
- PDF text extraction does not read text inside scanned images or complex tables reliably.
- Retrieval quality depends on document quality, chunk size, and the embedding model.
- A local language model may still make mistakes. Check every answer against the cited source text.
- The sample HR policies (if used) are demonstration materials only, not real legal or company policies.

## GitHub submission

Before committing, ensure `chroma_db/`, `.venv/`, and large model files are not included. Push the source code, README, evaluation file, and only sample documents you are permitted to share.
