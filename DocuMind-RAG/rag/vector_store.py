"""Create and query the local ChromaDB vector database."""
from pathlib import Path
from typing import Any

import chromadb

PROJECT_ROOT = Path(__file__).resolve().parents[1]
CHROMA_PATH = PROJECT_ROOT / "chroma_db"
COLLECTION_NAME = "documind_documents"


def get_collection() -> Any:
    """Open (or create) a persistent local ChromaDB collection."""
    client = chromadb.PersistentClient(path=str(CHROMA_PATH))
    return client.get_or_create_collection(
        name=COLLECTION_NAME,
        metadata={"hnsw:space": "cosine"},
    )


def is_document_indexed(collection: Any, document_id: str) -> bool:
    """Check whether this exact PDF content was already indexed."""
    result = collection.get(where={"doc_id": document_id}, include=["metadatas"])
    return bool(result.get("ids"))


def add_chunks(
    collection: Any,
    chunks: list[dict[str, Any]],
    embeddings: list[list[float]],
    filename: str,
    document_id: str,
) -> int:
    """Save chunks, vectors, and source metadata. Returns number saved."""
    if not chunks:
        return 0

    ids = [f"{document_id}_{chunk['chunk_index']:06d}" for chunk in chunks]
    documents = [chunk["text"] for chunk in chunks]
    metadatas = [
        {
            "source": filename,
            "page": int(chunk["page"]),
            "doc_id": document_id,
            "chunk_index": int(chunk["chunk_index"]),
        }
        for chunk in chunks
    ]

    collection.add(
        ids=ids,
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas,
    )
    return len(chunks)


def search_chunks(
    collection: Any,
    query_embedding: list[float],
    top_k: int = 4,
) -> list[dict[str, Any]]:
    """Retrieve the most similar stored chunks for a question."""
    total = collection.count()
    if total == 0:
        return []

    result = collection.query(
        query_embeddings=[query_embedding],
        n_results=min(top_k, total),
        include=["documents", "metadatas", "distances"],
    )

    documents = (result.get("documents") or [[]])[0]
    metadatas = (result.get("metadatas") or [[]])[0]
    distances = (result.get("distances") or [[]])[0]

    matches: list[dict[str, Any]] = []
    for index, document in enumerate(documents):
        matches.append(
            {
                "text": document,
                "metadata": metadatas[index] if index < len(metadatas) else {},
                "distance": distances[index] if index < len(distances) else None,
            }
        )
    return matches


def list_indexed_documents(collection: Any) -> list[str]:
    """Return unique source filenames currently represented in the collection."""
    result = collection.get(include=["metadatas"])
    names = {
        item.get("source", "Unknown file")
        for item in (result.get("metadatas") or [])
        if item
    }
    return sorted(names)
