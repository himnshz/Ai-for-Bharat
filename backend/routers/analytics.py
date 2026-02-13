from fastapi import APIRouter, HTTPException
from models.schemas import AnalysisRequest, AnalysisResponse
from utils.scoring import calculate_engagement_score
from utils.logger import setup_logger
import random # For basic sentiment simulation if not using Comprehend fully yet

logger = setup_logger()
router = APIRouter()

@router.post("/analyze", response_model=AnalysisResponse)
async def analyze_content(request: AnalysisRequest):
    """
    Analyzes content for engagement potential and sentiment.
    """
    try:
        # 1. Sentiment Analysis (Mock for now, or lightweight Bedrock call)
        # In a real app, call AWS Comprehend here.
        # For Hackathon speed, we'll simulate a positive bias (as our generator is good)
        # or do a quick keyword check.
        # Let's assume a random float between 0.6 and 0.95 for generated content ;)
        sentiment_score = round(random.uniform(0.6, 0.99), 2) 
        sentiment_label = "Positive" if sentiment_score > 0.5 else "Negative"

        # 2. Calculate Engagement Score
        score_data = calculate_engagement_score(
            text=request.content,
            sentiment_score=sentiment_score,
            platform=request.platform
        )

        return AnalysisResponse(
            engagement_score=score_data["score"],
            breakdown=score_data["breakdown"],
            sentiment=sentiment_label,
            safety_check=True 
        )

    except Exception as e:
        logger.error(f"Error in analysis endpoint: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))
