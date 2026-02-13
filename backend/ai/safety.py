def check_safety(text: str) -> bool:
    """
    Basic safety check for generated content.
    In a real production app, this would use AWS Comprehend's toxicity detection
    or Bedrock Guardrails.
    
    For Hackathon: Keyword matching.
    """
    unsafe_keywords = [
        "hate", "kill", "suicide", "bomb", "fraud", "scam"
    ]
    
    text_lower = text.lower()
    for keyword in unsafe_keywords:
        if keyword in text_lower:
            return False # Unsafe
            
    return True # Safe
