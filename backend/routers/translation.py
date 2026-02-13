from fastapi import APIRouter, HTTPException
from models.schemas import TranslationRequest, TranslationResponse
from ai.bedrock_client import BedrockClient
from ai.prompt_engine import build_translation_prompt
from utils.logger import setup_logger

logger = setup_logger()
router = APIRouter()
bedrock = BedrockClient()

@router.post("/translate", response_model=TranslationResponse)
async def translate_content(request: TranslationRequest):
    """
    Translates content to the target language.
    """
    try:
        # 1. Validation
        if not request.content or not request.content.strip():
            raise HTTPException(status_code=400, detail="Content cannot be empty")

        # 2. Build Prompt
        prompt = build_translation_prompt(
            content=request.content,
            target_language=request.target_language,
            culturally_adapted=request.culturally_adapted
        )
        
        # 3. Call Bedrock
        translated_text = await bedrock.generate_text(prompt)
        
        if not translated_text:
             raise HTTPException(status_code=500, detail="Failed to translate content")

        return TranslationResponse(translated_content=translated_text)

    except Exception as e:
        logger.error(f"Error in translation endpoint: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))
