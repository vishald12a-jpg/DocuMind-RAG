# Project Report: DocuMind – Document Q&A Assistant Using RAG

## 1. Abstract
Describe the problem of manually searching multiple documents and how this project uses retrieval-augmented generation to answer questions with supporting source references.

## 2. Objectives
- Extract text from PDF documents.
- Split the text into overlapping chunks.
- Convert chunks into embeddings using `all-MiniLM-L6-v2`.
- Store and retrieve embeddings using ChromaDB.
- Generate answers from retrieved passages using local Ollama/Llama 3.2.
- Display the answer and source document/page in Streamlit.

## 3. Technologies Used
List Python, PyPDF, Sentence Transformers, ChromaDB, Ollama/Llama 3.2, Streamlit, and Git/GitHub. State the versions actually installed.

## 4. System Workflow
Explain PDF upload → extraction → chunking → embedding → vector storage → question embedding → similarity search → context construction → local LLM answer → source display.

## 5. Implementation
Describe the responsibility of `document_loader.py`, `text_chunker.py`, `embeddings.py`, `vector_store.py`, `rag_pipeline.py`, and `app.py`.

## 6. Evaluation
Include 10–15 questions. For each, record expected answer, generated answer, retrieved filename/page, and whether the answer was correct and grounded. Include questions whose answers are absent from the documents.

## 7. Results and Limitations
Report actual results, errors observed, and limitations such as scanned PDFs, complex tables, retrieval misses, and local model speed. Do not claim a numeric accuracy score unless you calculated it from your test set.

## 8. Conclusion and Future Work
Summarise what works. Possible future improvements: OCR for scanned PDFs, better chunking, reranking, support for DOCX, user login, and more rigorous retrieval evaluation.
