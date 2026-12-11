"""Load the embedding model and convert text to vectors."""
from functools import lru_cache

from sentence_transformers import SentenceTransformer

EMBEDDING_MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"


@lru_cache(maxsize=1)
def load_embedding_model() -> SentenceTransformer:
    """Load the model once per application process."""
    return SentenceTransformer(EMBEDDING_MODEL_NAME, device="cpu")


def embed_texts(model: SentenceTransformer, texts: list[str]) -> list[list[float]]:
    """Convert multiple text strings into Chroma-compatible vectors."""
    if not texts:
        return []
    vectors = model.encode(
        texts,
        normalize_embeddings=True,
        show_progress_bar=False,
        convert_to_numpy=True,
    )
    return vectors.tolist()
