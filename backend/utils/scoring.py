def calculate_engagement_score(text: str, sentiment_score: float, platform: str) -> dict:
    """
    Calculates a heuristic engagement score based on content analysis.
    
    Formula:
    Score = (SentimentWeight * 0.4) + (HashtagCount * 10) + (Length / 10) + PlatformBonus
    
    Args:
        text (str): The generated content.
        sentiment_score (float): Content sentiment score (0.0 to 1.0, where 1.0 is positive).
        platform (str): Target platform (e.g., 'Instagram', 'Twitter').
        
    Returns:
        dict: Breakdown of the score.
    """
    
    # 1. Hashtag Score
    hashtags = [word for word in text.split() if word.startswith("#")]
    hashtag_count = len(hashtags)
    hashtag_score = min(hashtag_count * 10, 30) # Cap at 30 points
    
    # 2. Length Score (Optimal limits per platform)
    length = len(text)
    length_score = 0
    if platform.lower() == "twitter":
        if 50 <= length <= 280:
            length_score = 20
        else:
            length_score = 10
    elif platform.lower() == "instagram":
         if 100 <= length <= 500:
             length_score = 20
         else:
             length_score = 10
    else:
        length_score = 15

    # 3. Sentiment Impact
    # Positive sentiment generally drives better engagement, but controversy (negative) can too.
    # For this hackathon, we assume positive = better.
    sentiment_component = int(sentiment_score * 40) # Max 40 points
    
    # Total Score
    total_score = hashtag_score + length_score + sentiment_component
    total_score = min(total_score, 100) # Cap at 100
    
    return {
        "score": total_score,
        "breakdown": {
            "hashtag_score": hashtag_score,
            "length_score": length_score,
            "sentiment_score": sentiment_component
        }
    }
