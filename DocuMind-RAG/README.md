# DocuMind – Document Q&A Assistant Using RAG

## About the Project

DocuMind is a simple application that helps users find information from PDF documents.

Normally, we need to open a PDF and search through different pages to find an answer. In this project, users can upload PDF files and ask questions directly. The application reads the documents, finds the related information and generates an answer.

It uses RAG (Retrieval-Augmented Generation) to find answers from uploaded documents instead of depending only on the language model's general knowledge.

## Technologies Used

- Python
- Streamlit
- PyPDF
- Sentence Transformers
- ChromaDB
- Ollama
- Qwen 2.5 (0.5B)

## Project Features

- Upload multiple PDF documents.
- Extract text from PDF files.
- Split the text into smaller sections.
- Convert text into embeddings.
- Store document information in ChromaDB.
- Search for relevant information based on user questions.
- Generate answers using a local language model.
- Display the source document and page number.
- Handle questions when the required information is not available.

## How the Project Works

1. The user uploads PDF documents.
2. The application extracts text from the PDFs.
3. The extracted text is divided into smaller chunks.
4. Embeddings are created using Sentence Transformers.
5. The embeddings are stored in ChromaDB.
6. The user asks a question.
7. The application searches for related information.
8. The retrieved content is sent to the Ollama model.
9. The application displays the answer along with its source information.

## Project Folder Structure

```text
DocuMind-RAG/
│
├── app.py
│
├── rag/
│   ├── __init__.py
│   ├── document_loader.py
│   ├── text_chunker.py
│   ├── embeddings.py
│   ├── vector_store.py
│   └── rag_pipeline.py
│
├── evaluation/
│   └── test_questions.json
│
├── sample_documents/
│
├── requirements.txt
├── README.md
├── REPORT_TEMPLATE.md
└── .gitignore
```

The `chroma_db` folder is created automatically when documents are processed. It is stored locally and is not uploaded to GitHub.

## Requirements

Install the following before running the project:

- Python 3.11
- Visual Studio Code
- Git
- Ollama

Download links:

- Python: https://www.python.org/downloads/
- VS Code: https://code.visualstudio.com/
- Git: https://git-scm.com/downloads
- Ollama: https://ollama.com/download

## Installation Steps

### 1. Clone the Project

Open the VS Code terminal and run:

```powershell
git clone https://github.com/vishald12a-jpg/DocuMind-RAG.git
```

Open the project folder:

```powershell
cd DocuMind-RAG
```

### 2. Create a Virtual Environment

```powershell
py -3.11 -m venv .venv
```

### 3. Activate the Environment

```powershell
.\.venv\Scripts\Activate.ps1
```

If activation is blocked, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Then activate it again.

### 4. Install the Required Packages

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 5. Download the Ollama Model

Download the model:

```powershell
ollama pull qwen2.5:0.5b
```

Run the model to check whether it is working:

```powershell
ollama run qwen2.5:0.5b
```

After testing, type `/bye` to exit.

Make sure the model name in `rag/rag_pipeline.py` is:

```python
OLLAMA_MODEL = "qwen2.5:0.5b"
```

## How to Run the Project

After completing the installation, run:

```powershell
python -m streamlit run app.py
```

The application will open in your browser.

If it does not open automatically, visit:

http://localhost:8501

## How to Use the Application

1. Open the application.
2. Upload the sample PDF documents from the `sample_documents` folder.
3. Click **Process uploaded PDFs**.
4. Wait until document processing is completed.
5. Enter a question in the chat box.
6. View the generated answer.
7. Expand **View retrieved source passages** to check where the information came from.

The sample PDFs contain fictional policy information and are provided only for project testing.

## Sample Evaluation Questions

The project includes 12 questions to check whether the application is working correctly.

Some examples are:

1. How many days of annual leave does a full-time employee receive?
2. How should an employee request planned leave?
3. What are the rules for recording working hours?
4. Can employees work remotely?
5. Which expenses can employees claim for reimbursement?
6. What proof must be submitted with an expense claim?
7. How should employees report a potential conflict of interest?
8. What should an employee do if they notice a possible data security incident?

The remaining questions are available in `evaluation/test_questions.json`.

The evaluation checks whether the correct answer is generated, whether the correct document is retrieved and whether the answer is supported by the source.

The results are recorded in `evaluation_results.xlsx`.

## Limitations

- The application works with text-based PDF documents.
- Scanned PDFs are not supported because OCR is not included.
- Answer quality depends on the uploaded documents.
- Sometimes the local language model may take longer to respond.
- Generated answers should always be checked against the original document.

## Future Improvements

- Add support for Word documents.
- Add OCR for scanned PDFs.
- Improve answer accuracy.
- Support more language models.
- Improve the user interface.
- Add more test questions for evaluation.

## Author

**Vishal D.**

B.E. Computer Science and Engineering  
Agni College of Technology

GitHub: https://github.com/vishald12a-jpg

## Project Details

**Project Name:** DocuMind – Document Q&A Assistant Using RAG

**Domain:** AI and Machine Learning

**Technology:** Python, Streamlit, ChromaDB, Sentence Transformers and Ollama

**GitHub Repository:** https://github.com/vishald12a-jpg/DocuMind-RAG
