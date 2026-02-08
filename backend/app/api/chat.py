# app/api/chat.py
from fastapi import APIRouter
from app.models.schema import ChatRequest
from app.services.parser_service import parse_user_input
from app.services.recipe_service import load_recipes, recommend_recipes
from app.services.reason_service import generate_reason
from app.services.retrieval_service import retrieve_recipes

router = APIRouter()

@router.post("/chat")
def chat(req: ChatRequest):
    parsed = parse_user_input(req.message)
    
     # ① 语义召回（RAG 的 R）
    candidates = retrieve_recipes(req.message, top_k=5)
     # ② 在候选集上做规则排序（RAG 的 A）
    recommended = recommend_recipes(
        user_ingredients=parsed.ingredients,
        diet_preference=parsed.diet_preference,
        candidate_recipes=candidates   # 👈 新参数
    )
    all_recipes = load_recipes()
    # recommended = recommend_recipes(
    #     all_recipes,
    #     parsed.ingredients,
    #     parsed.diet_preference
    # )
    
    # 为每个推荐菜品生成理由
    for recipe in recommended:
        recipe["reason"] = generate_reason(parsed, recipe)  # 直接传入 parsed 对象
        
    return {
        "parsed": parsed.model_dump(),
        "recommended": recommended
    }