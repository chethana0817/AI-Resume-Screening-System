def match_skills(extracted_skills, required_skills):
    """
    Match extracted skills with required skills.
    """
    required_lower = [s.lower() for s in required_skills]
    matched = [s for s in extracted_skills if s in required_lower]
    missing = [s for s in required_lower if s not in extracted_skills]
    score = len(matched) / len(required_skills) * 100 if required_skills else 0
    return matched, missing, round(score, 2)