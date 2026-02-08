# app/services/llm_service.py
from openai import OpenAI
import os

_client = None

def get_client():
    global _client
    if _client is None:
        _client = OpenAI(
          api_key="sk-5c3ef01a3b5b475bafe94d5051c6ef0b",  # ✅ 直接字符串
            base_url="https://api.deepseek.com"
        )
    return _client


def call_deepseek(system_prompt: str, user_prompt: str) -> str:
    client = get_client()
    resp = client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        temperature=0.2
    )
    return resp.choices[0].message.content
