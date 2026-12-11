"""Streamlit user interface for DocuMind RAG."""
import hashlib

import streamlit as st

from rag.document_loader import extract_pdf_pages
from rag.embeddings import embed_texts, load_embedding_model
from rag.rag_pipeline import OLLAMA_MODEL, answer_question
from rag.text_chunker import create_chunks
from rag.vector_store import (
    add_chunks,
    get_collection,
    is_document_indexed,
    list_indexed_documents,
)

st.set_page_config(page_title="DocuMind RAG", page_icon="📚", layout="wide")
st.title("📚 DocuMind – Document Q&A Assistant")
st.caption("Ask questions from your uploaded PDF documents. Answers are generated from retrieved document text.")


@st.cache_resource
def get_models_and_collection():
    embedding_model = load_embedding_model()
    collection = get_collection()
    return embedding_model, collection


try:
    with st.spinner("Loading the embedding model and local vector database..."):
        embedding_model, collection = get_models_and_collection()
except Exception as exc:
    st.error(f"Could not initialize the RAG system: {exc}")
    st.stop()

if "messages" not in st.session_state:
    st.session_state.messages = []

with st.sidebar:
    st.header("1. Add documents")
    uploaded_files = st.file_uploader(
        "Choose PDF files",
        type=["pdf"],
        accept_multiple_files=True,
        help="Use text-based PDFs. Scanned image-only PDFs are not supported in this version.",
    )

    if st.button("Process uploaded PDFs", type="primary", use_container_width=True):
        if not uploaded_files:
            st.warning("Select at least one PDF first.")
        else:
            total_added = 0
            skipped = 0
            failed: list[str] = []
            progress = st.progress(0)

            for file_number, uploaded_file in enumerate(uploaded_files, start=1):
                try:
                    pdf_bytes = uploaded_file.getvalue()
                    document_id = hashlib.sha256(pdf_bytes).hexdigest()

                    if is_document_indexed(collection, document_id):
                        skipped += 1
                        progress.progress(file_number / len(uploaded_files))
                        continue

                    pages = extract_pdf_pages(pdf_bytes)
                    chunks = create_chunks(pages)
                    texts = [chunk["text"] for chunk in chunks]
                    vectors = embed_texts(embedding_model, texts)
                    total_added += add_chunks(
                        collection=collection,
                        chunks=chunks,
                        embeddings=vectors,
                        filename=uploaded_file.name,
                        document_id=document_id,
                    )
                except Exception as exc:
                    failed.append(f"{uploaded_file.name}: {exc}")
                progress.progress(file_number / len(uploaded_files))

            if total_added:
                st.success(f"Indexed {total_added} text chunks.")
            if skipped:
                st.info(f"Skipped {skipped} PDF(s) already in the database.")
            for message in failed:
                st.error(message)

    st.divider()
    st.header("2. Database status")
    st.metric("Stored text chunks", collection.count())
    indexed_files = list_indexed_documents(collection)
    if indexed_files:
        st.write("Indexed documents:")
        for filename in indexed_files:
            st.write(f"• {filename}")
    else:
        st.caption("No documents indexed yet.")

    st.divider()
    st.caption(f"Local LLM: {OLLAMA_MODEL}")
    if st.button("Clear chat history", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

# Re-display previous conversation after Streamlit reruns.
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if message.get("sources"):
            with st.expander("View retrieved source passages"):
                for source in message["sources"]:
                    st.markdown(
                        f"**[Source {source['number']}] {source['source']} – page {source['page']}**"
                    )
                    st.write(source["text"])

question = st.chat_input("Ask a question about your uploaded documents...")
if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Searching documents and generating an answer..."):
            try:
                answer, sources = answer_question(
                    question=question,
                    collection=collection,
                    embedding_model=embedding_model,
                    top_k=4,
                )
                st.markdown(answer)
                if sources:
                    with st.expander("View retrieved source passages"):
                        for source in sources:
                            st.markdown(
                                f"**[Source {source['number']}] {source['source']} – page {source['page']}**"
                            )
                            st.write(source["text"])
                st.session_state.messages.append(
                    {"role": "assistant", "content": answer, "sources": sources}
                )
            except Exception as exc:
                error_message = f"Error: {exc}"
                st.error(error_message)
                st.session_state.messages.append(
                    {"role": "assistant", "content": error_message, "sources": []}
                )
