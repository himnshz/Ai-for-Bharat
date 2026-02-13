from pydantic import BaseModel, Field
from typing import Optional, List, Dict

class GenerationRequest(BaseModel):
    topic: str = Field(..., example="New EV scooter launch")
    platform: str = Field(..., example="Instagram")
    persona: str = Field(..., example="Tier2 Youth")
    language: str = Field(..., example="Hindi")

class GenerationResponse(BaseModel):
    content: str
    metadata: Dict[str, str]

class AnalysisRequest(BaseModel):
    content: str
    platform: str

class AnalysisResponse(BaseModel):
    engagement_score: int
    breakdown: Dict[str, float]
    sentiment: str
    safety_check: bool

class TranslationRequest(BaseModel):
    content: str = Field(..., example="This is a post content to be translated.")
    target_language: str = Field(..., example="Tamil")
    culturally_adapted: bool = Field(False, description="Whether to adapt idioms and examples for the target culture")

class TranslationResponse(BaseModel):
    translated_content: str
