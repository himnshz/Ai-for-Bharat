PERSONA_GUIDELINES = {
    "Tier2 Youth": {
        "tone": "Casual, relatable, high energy",
        "emoji_density": "High (3-5 per post)",
        "language_style": "Hinglish mixed, simple vocabulary, slang friendly",
        "instructions": "Focus on aspirations, lifestyle, and trends. Use colloquialisms like 'Scene sort hai', 'Bawaal'."
    },
    "Corporate Professional": {
        "tone": "Formal, insightful, professional",
        "emoji_density": "Low (0-1 minimal)",
        "language_style": "English with industry jargon",
        "instructions": "Focus on productivity, career growth, and industry insights. concise and impactful."
    },
    "Home Maker": {
        "tone": "Warm, caring, community-focused",
        "emoji_density": "Medium (2-3 warm emojis)",
        "language_style": "Polite Hindi/Regional, emotional connection",
        "instructions": "Focus on family, health, and savings. Use respectful addressal."
    }
}

PLATFORM_CONSTRAINTS = {
    "Instagram": "Visual-first description, 2-3 paragraphs, 10-15 hashtags block at bottom.",
    "Twitter": "Short, punchy, under 280 chars. 2-3 inline hashtags.",
    "LinkedIn": "Professional structure, bullet points, clear CTA, minimal hashtags."
}

def build_prompt(topic: str, platform: str, persona: str, language: str) -> str:
    """
    Constructs a detailed prompt based on persona and platform context.
    """
    
    persona_data = PERSONA_GUIDELINES.get(persona, PERSONA_GUIDELINES["Tier2 Youth"])
    platform_rules = PLATFORM_CONSTRAINTS.get(platform, "General social media post")
    
    prompt = f"""
    You are an expert social media content creator for the Indian market.
    
    **Task**: Create a {platform} post about: "{topic}"
    
    **Target Audience Profile ({persona})**:
    - Tone: {persona_data['tone']}
    - Style: {persona_data['language_style']}
    - Emoji Usage: {persona_data['emoji_density']}
    - Key Instructions: {persona_data['instructions']}
    
    **Platform Rules ({platform})**:
    {platform_rules}
    
    **Output Language**: {language} 
    (If language is Hindi/Tamil/etc, ensure the script is accurate. If Hinglish, mix English and Hindi naturally).
    
    **Output Format**:
    Return ONLY the post content. Do not include "Here is the post" or explanations.
    """
    
    
    return prompt

def build_translation_prompt(content: str, target_language: str, culturally_adapted: bool = False) -> str:
    """
    Constructs a prompt for translating content while preserving formatting and tone.
    """
    adaptation_instruction = ""
    if culturally_adapted:
        adaptation_instruction = """
        - CULTURAL ADAPTATION: Adapt idioms, metaphors, and examples to be culturally relevant for the target audience in India. 
        - If the content mentions concepts not native to the target culture, find a suitable local equivalent.
        """
    else:
        adaptation_instruction = "- Translate the meaning accurately without changing the cultural context."

    prompt = f"""
    You are an expert multi-lingual content creator for India.
    
    **Task**: Translate the following social media post into {target_language}.
    
    **Constraints & Preservation Rules**:
    1. **Format Preservation**: Keep all line breaks, paragraphs, and lists EXACTLY as they are in the original.
    2. **Hashtags**: Translate hashtags if they are generic words (e.g., #Love -> #Pyaar), but keep proper nouns or brand names in English/Original script as appropriate for the platform.
    3. **Emojis**: Keep all emojis exactly where they are.
    4. **Tone**: Maintain the original tone (e.g., if casual/Hinglish, keep the translation casual).
    
    **Adaptation Mode**:
    {adaptation_instruction}
    
    **Input Content**:
    {content}
    
    **Output**:
    Return ONLY the translated content. Do not include "Here is the translation" or any other conversational text.
    """
    return prompt
