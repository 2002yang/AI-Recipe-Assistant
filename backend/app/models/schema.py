from pydantic import BaseModel
from typing import List, Optional,Dict  

# class ChatRequest(BaseModel):
#     message: str
#     session_id: Optional[str] = None
class ChatRequest(BaseModel):
    message: str
    weights: Optional[Dict[str, float]] = None

class ParsedUserProfile(BaseModel):
    ingredients: List[str]
    diet_preference: Optional[str] = ""
    allergy: Optional[str] = ""
    intent: str
