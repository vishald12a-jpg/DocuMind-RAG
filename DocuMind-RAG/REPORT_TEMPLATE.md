# Project Report – DocuMind: Document Q&A Assistant Using RAG

## 1. Introduction

Finding specific information from large PDF documents can take a lot of time. Users may need to open different files and search through several pages to find the required answer.

To solve this problem, I developed DocuMind, a document question-answering application using Retrieval-Augmented Generation (RAG).

The application allows users to upload PDF documents and ask questions. It searches the uploaded documents, finds related information and generates answers using a locally running language model.

## 2. Objectives

The main objectives of this project are:

- To upload and read PDF documents.
- To extract text from the uploaded files.
- To divide the extracted text into smaller chunks.
- To generate embeddings using Sentence Transformers.
- To store document information in ChromaDB.
- To retrieve relevant information based on user questions.
- To generate answers using a local Ollama model.
- To display answers with their source document and page details.
- To check whether the application provides correct answers.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.11 | Main programming language |
| Streamlit | Application interface |
| PyPDF | Extracting text from PDF files |
| Sentence Transformers | Creating text embeddings |
| all-MiniLM-L6-v2 | Embedding model |
| ChromaDB | Storing and searching document embeddings |
| Ollama | Running the language model locally |
| Qwen 2.5 (0.5B) | Generating answers |
| Git and GitHub | Managing and sharing project code |

*Note: Mention the actual versions installed on your computer in the final report.*

## 4. System Workflow

The application works through the following steps:

1. **PDF Upload:** Users upload PDF documents through the application.
2. **Text Extraction:** The system reads the PDF files and extracts the available text.
3. **Text Chunking:** The extracted text is divided into smaller sections.
4. **Embedding Creation:** Each section is converted into numerical embeddings.
5. **Vector Storage:** The embeddings and text are stored in ChromaDB.
6. **Question Input:** The user enters a question in the application.
7. **Similarity Search:** The system searches for document sections related to the question.
8. **Context Preparation:** The retrieved sections are prepared and passed to the language model.
9. **Answer Generation:** Ollama generates an answer using the retrieved information.
10. **Result Display:** The application displays the answer and its source document details.

## 5. Implementation

The project is divided into different Python files. Each file handles a particular task.

### 5.1 app.py

This is the main application file. It runs the Streamlit interface, accepts PDF uploads and allows users to ask questions.

### 5.2 document_loader.py

This file is responsible for reading PDF documents and extracting their text.

### 5.3 text_chunker.py

This file divides the extracted text into smaller sections so that relevant information can be retrieved easily.

### 5.4 embeddings.py

This file uses the Sentence Transformers model to convert text into numerical embeddings.

### 5.5 vector_store.py

This file stores document embeddings in ChromaDB and retrieves relevant sections when a question is asked.

### 5.6 rag_pipeline.py

This file connects the retrieval process with the language model. It collects relevant document content and generates the final answer using Ollama.

## 6. Testing and Evaluation

The application is tested using 12 questions based on the sample PDF documents.

The questions cover different topics such as:

- Annual leave details.
- Attendance rules.
- Remote work policies.
- Expense reimbursement.
- Employee code of conduct.
- Data security.

Some questions are also included where the required information is not available in the uploaded documents. These tests help check whether the application correctly identifies missing information.

The following details are recorded during evaluation:

| Evaluation Field | Description |
|---|---|
| Test Question | Question entered by the user |
| Expected Answer | Correct answer from the source document |
| Generated Answer | Answer produced by the application |
| Retrieved Source | Document and page retrieved |
| Retrieval Relevance | Whether the correct information was retrieved |
| Answer Correctness | Whether the generated answer is correct |
| Source Grounding | Whether the answer is supported by the document |

The complete evaluation results are maintained separately in `evaluation_results.xlsx`.

## 7. Results and Limitations

### Results

The project demonstrates how users can ask questions about uploaded PDF documents instead of searching through them manually.

The application performs PDF text extraction, text chunking, embedding generation, vector storage, document retrieval and answer generation.

The retrieved source passages can also be checked to understand where the answer came from.

*Add your actual test results and screenshots in this section after completing the evaluation.*

### Limitations

- Scanned PDF documents are not supported because OCR is not included.
- Complex tables may not be extracted correctly.
- Incorrect or incomplete document retrieval can affect the answer.
- The local language model may take time to generate responses.
- The quality of answers depends on the uploaded documents and the retrieved information.

## 8. Conclusion

DocuMind was developed to make searching for information in PDF documents easier.

The application combines PDF text extraction, embeddings, ChromaDB and a local language model to answer user questions.

Through this project, I learned how document processing, vector databases and Retrieval-Augmented Generation work together in a practical application.

## 9. Future Improvements

The project can be improved further by adding:

- OCR support for scanned PDF documents.
- Support for Word and text files.
- Better document retrieval methods.
- Improved answer generation speed.
- User login and document management.
- More test questions and detailed evaluation.
- A better interface for managing multiple documents.

## 10. Project Details

**Project Title:** DocuMind – Document Q&A Assistant Using RAG

**Domain:** Artificial Intelligence and Machine Learning

**Programming Language:** Python

**Interface:** Streamlit

**Language Model:** Qwen 2.5 (0.5B) through Ollama

**Vector Database:** ChromaDB

**Author:** Vishal D.

**Department:** Computer Science and Engineering

**College:** Agni College of Technology

**GitHub Repository:** https://github.com/vishald12a-jpg/DocuMind-RAG
