def extract_skills(text):
    """
    Extracts technical and soft skills from text using keyword matching.
    """
    technical_keywords = [
        "python", "java", "sql", "machine learning", "cloud", "nlp", "data analysis",
        "javascript", "react", "aws", "azure", "docker", "kubernetes", "c++", "pytorch",
        "tensorflow", "pandas", "numpy", "scikit-learn"
    ]
    
    soft_keywords = [
        "communication", "teamwork", "leadership", "problem solving", "collaboration",
        "adaptability", "time management", "creativity", "interpersonal"
    ]

    text = text.lower()
    
    found_technical = [skill for skill in technical_keywords if skill in text]
    found_soft = [skill for skill in soft_keywords if skill in text]
    
    return {
        "technical_skills": found_technical,
        "soft_skills": found_soft
    }
