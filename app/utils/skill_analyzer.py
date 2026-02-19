def analyze_skill_gap(student_skills, required_skills):
    """
    Analyze the gap between student skills and company required skills
    
    Args:
        student_skills (str): Comma-separated string of student skills
        required_skills (str): Comma-separated string of required skills
    
    Returns:
        dict: Analysis results with missing skills and match percentage
    """
    if not student_skills:
        student_skills = ''
    if not required_skills:
        required_skills = ''
    
    # Convert to sets for comparison
    student_set = set([skill.strip().lower() for skill in student_skills.split(',') if skill.strip()])
    required_set = set([skill.strip().lower() for skill in required_skills.split(',') if skill.strip()])
    
    if not required_set:
        return {
            'missing': [],
            'match_percentage': 100,
            'has_all': True,
            'message': 'No specific skills required'
        }
    
    if not student_set:
        return {
            'missing': list(required_set),
            'match_percentage': 0,
            'has_all': False,
            'message': 'Add skills to see match percentage'
        }
    
    # Calculate missing skills and match percentage
    missing_skills = required_set - student_set
    match_percentage = (len(student_set & required_set) / len(required_set)) * 100
    
    return {
        'missing': list(missing_skills),
        'match_percentage': round(match_percentage, 2),
        'has_all': len(missing_skills) == 0,
        'message': get_recommendation(match_percentage, len(missing_skills))
    }

def get_recommendation(match_percentage, missing_count):
    """Generate recommendation based on match percentage"""
    if match_percentage >= 80:
        return "Excellent match! You're a strong candidate."
    elif match_percentage >= 60:
        return f"Good match. Consider learning {missing_count} missing skills to strengthen your profile."
    elif match_percentage >= 40:
        return f"Moderate match. Focus on acquiring {missing_count} key skills."
    else:
        return f"Significant skill gap. Need to learn {missing_count} required skills."