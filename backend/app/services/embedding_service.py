from sentence_transformers import SentenceTransformer
import numpy as np

_model = None

def get_embedding_model():
    global _model
    if _model is None:
        _model = SentenceTransformer("all-MiniLM-L6-v2")
    return _model


def embed_texts(texts: list[str]) -> np.ndarray:
    model = get_embedding_model()
    return model.encode(texts, normalize_embeddings=True)


def embed_text(text: str) -> np.ndarray:
    model = get_embedding_model()
    return model.encode([text], normalize_embeddings=True)[0]
