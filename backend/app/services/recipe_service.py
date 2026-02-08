# app/services/recipe_service.py
from typing import List, Dict, Optional

from app.services.data_service import load_recipes
from app.services.retrieval_service import embed_text, cosine_similarity

# ---------- 权重 ----------
WEIGHT_INGREDIENT = 0.4
WEIGHT_DIET = 0.2
WEIGHT_SEMANTIC = 0.4

# ---------- 阈值 ----------
MIN_SEMANTIC_SCORE = 0.35
MIN_INGREDIENT_MATCH = 1

# ---------- 主食规则 ----------
STAPLE_KEYWORDS = ["饭", "米饭", "面", "面条", "粉", "馒头", "主食"]
STAPLE_PENALTY = 0.7  # 👈 主食降权系数


def user_wants_staple(user_ingredients: List[str]) -> bool:
    """
    判断用户是否明确提到主食
    """
    text = " ".join(user_ingredients)
    return any(keyword in text for keyword in STAPLE_KEYWORDS)


def recommend_recipes(
    user_ingredients: List[str],
    diet_preference: Optional[str],
    candidate_recipes: Optional[List[Dict]] = None
) -> List[Dict]:
    """
    RAG - A：规则 + 业务打分 + 主食降权
    """

    recipes = candidate_recipes or load_recipes()

    user_text = " ".join(user_ingredients)
    user_vector = embed_text(user_text)
    wants_staple = user_wants_staple(user_ingredients)

    results = []

    for recipe in recipes:
        recipe_ingredients = recipe.get("ingredients", [])
        recipe_tags = recipe.get("tags", [])
        recipe_type = recipe.get("type", "菜")

        # ---------- 1. 食材匹配 ----------
        matched = list(set(user_ingredients) & set(recipe_ingredients))
        if len(matched) < MIN_INGREDIENT_MATCH:
            continue

        ingredient_score = len(matched) / max(len(recipe_ingredients), 1)

        # ---------- 2. 饮食偏好 ----------
        diet_score = 0.0
        if diet_preference:
            diet_score = 1.0 if diet_preference in recipe_tags else 0.0

        # ---------- 3. 语义相似 ----------
        recipe_text = recipe["name"] + " " + " ".join(recipe_ingredients)
        recipe_vector = embed_text(recipe_text)
        semantic_score = cosine_similarity(user_vector, recipe_vector)

        if semantic_score < MIN_SEMANTIC_SCORE:
            continue

        # ---------- 4. 综合评分 ----------
        final_score = (
            ingredient_score * WEIGHT_INGREDIENT
            + diet_score * WEIGHT_DIET
            + semantic_score * WEIGHT_SEMANTIC
        )

        # ---------- 5. 主食降权（关键） ----------
        if recipe_type == "主食" and not wants_staple:
            final_score *= STAPLE_PENALTY

        results.append({
            "id": recipe["id"],
            "name": recipe["name"],
            "matched_ingredients": matched,
            "time": recipe.get("time"),
            "score": round(final_score, 2),
            "score_detail": {
                "ingredient": round(ingredient_score, 2),
                "diet": round(diet_score, 2),
                "semantic": round(semantic_score, 2),
                "staple_penalty": (
                    STAPLE_PENALTY if recipe_type == "主食" and not wants_staple else 1.0
                )
            }
        })

    results.sort(key=lambda x: x["score"], reverse=True)
    return results
