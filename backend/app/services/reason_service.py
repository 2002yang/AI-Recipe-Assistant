# app/services/reason_service.py
from app.services.llm_service import call_deepseek
from app.models.schema import ParsedUserProfile  # 添加导入

SYSTEM_PROMPT = """
你是一个美食推荐助手，请根据用户需求和菜品信息，
用一句自然语言解释为什么推荐这道菜。
要求：简短、口语化、不超过30字。
"""

def generate_reason(parsed: ParsedUserProfile, recipe: dict) -> str:  # 修改类型提示
    prompt = f"""
用户需求：
- 食材：{', '.join(parsed.ingredients) if parsed.ingredients else '无特定食材'}
- 饮食偏好：{parsed.diet_preference or '无特定偏好'}

推荐菜品：
- 名称：{recipe["name"]}
- 匹配食材：{recipe.get('matched_ingredients', [])}
- 用时：{recipe.get('time', 'N/A')}分钟
"""
    return call_deepseek(SYSTEM_PROMPT, prompt)