# app/services/retrieval_service.py
from typing import List, Dict
import numpy as np
from sentence_transformers import SentenceTransformer

from app.services.data_service import load_recipes

# ---------- 向量模型（进程级单例） ----------
_model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")


def embed_text(text: str) -> np.ndarray:
    """
    文本向量化
    """
    return _model.encode(text, normalize_embeddings=True)


def cosine_similarity(v1: np.ndarray, v2: np.ndarray) -> float:
    """
    余弦相似度
    """
    return float(np.dot(v1, v2))


def retrieve_recipes(query: str, top_k: int = 5) -> List[Dict]:
    """
    RAG - R：语义召回候选菜谱
    """
    recipes = load_recipes()
    query_vector = embed_text(query)

    scored = []
    for recipe in recipes:
        text = recipe["name"] + " " + " ".join(recipe.get("ingredients", []))
        recipe_vector = embed_text(text)
        score = cosine_similarity(query_vector, recipe_vector)

        recipe_copy = recipe.copy()
        recipe_copy["semantic_score"] = round(score, 3)
        scored.append(recipe_copy)

    scored.sort(key=lambda x: x["semantic_score"], reverse=True)
    return scored[:top_k]
