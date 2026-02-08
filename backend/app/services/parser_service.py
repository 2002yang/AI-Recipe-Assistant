import json
from app.services.llm_service import call_deepseek
from app.models.schema import ParsedUserProfile

SYSTEM_PROMPT = "你是后端服务模块，只做信息抽取。"

def parse_user_input(user_input: str) -> ParsedUserProfile:
    with open("app/prompts/parse_user.txt", encoding="utf-8") as f:
        prompt = f.read().replace("{{user_input}}", user_input)

    result = call_deepseek(SYSTEM_PROMPT, prompt)

    try:
        data = json.loads(result)
        return ParsedUserProfile(**data)
    except Exception:
        return ParsedUserProfile(
            ingredients=[],
            diet_preference="",
            allergy="",
            intent="unknown"
        )
