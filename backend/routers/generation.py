from fastapi import APIRouter, HTTPException, Depends
from models.schemas import GenerationRequest, GenerationResponse
from ai.bedrock_client import BedrockClient
from ai.prompt_engine import build_prompt
from ai.safety import check_safety
from utils.logger import setup_logger

logger = setup_logger()
router = APIRouter()
bedrock = BedrockClient()

@router.post("/generate", response_model=GenerationResponse)
async def generate_content(request: GenerationRequest):
    """
    Generates social media content based on inputs.
    """
    try:
        # 1. Build Prompt
        prompt = build_prompt(
            topic=request.topic,
            platform=request.platform,
            persona=request.persona,
            language=request.language
        )
        
        # 2. Call Bedrock (Async)
        content = await bedrock.generate_text(prompt)
        
        if unused_content := not content:
             raise HTTPException(status_code=500, detail="Failed to generate content from Bedrock")
             
        # 3. Safety Check
        if not check_safety(content):
             logger.warning(f"Unsafe content detected: {content[:50]}...")
             # For hackathon, we might flag it but still return with a warning, 
             # or return a generic message. Let's return a safe failure.
             raise HTTPException(status_code=400, detail="Generated content was flagged as unsafe.")

        return GenerationResponse(
            content=content,
            metadata={
                "persona": request.persona,
                "platform": request.platform,
                "language": request.language
            }
        )

    except Exception as e:
        logger.error(f"Error in generation endpoint: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))
