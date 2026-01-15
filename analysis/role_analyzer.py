def analyze_experience(text):
    """
    Analyzes job description to detect experience level (Junior, Mid-level, Senior).
    """
    senior_indicators = ["senior", "lead", "manager", "architect", "principal", "head", "director"]
    mid_indicators = ["mid-level", "associate", "intermediate", "experienced"]
    junior_indicators = ["junior", "entry-level", "fresher", "trainee", "graduate"]

    text = text.lower()
    
    senior_count = sum(1 for word in senior_indicators if word in text)
    mid_count = sum(1 for word in mid_indicators if word in text)
    junior_count = sum(1 for word in junior_indicators if word in text)

    if senior_count > 0:
        return "Senior"
    elif mid_count > 0:
        return "Mid-level"
    elif junior_count > 0:
        return "Junior"
    else:
        return "Mid-level" # Default
