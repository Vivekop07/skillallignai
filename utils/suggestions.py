def generate_suggestions(missing_skills, match_score):
    """
    Generates actionable, soft-guidance suggestions based on missing skills and match score.
    """
    suggestions = []
    
    # Suggestion based on missing skills
    if missing_skills:
        skill_str = ", ".join(missing_skills[:3])  # List top 3 to avoid overwhelming
        if len(missing_skills) > 3:
            skill_str += f" and {len(missing_skills) - 3} others"
            
        suggestions.append(f"Consider adding projects or experience that demonstrate: **{skill_str}**.")
        suggestions.append("Review the job description carefully and ensure you use similar terminology where applicable.")
    else:
        suggestions.append("Great job! Your resume covers the key technical skills mentioned in the job description.")
        
    # Suggestion based on score
    if match_score < 50:
        suggestions.append("Your resume might need significant tailoring for this specific role. Focus on highlighting relevant experience.")
    elif match_score < 75:
        suggestions.append("You have a good foundation. Strengthening your project descriptions with tangible results could boost your profile.")
    else:
        suggestions.append("Your profile is very well-aligned! fine-tune for formatting and clarity.")
        
    # Generic soft guidance
    suggestions.append("Ensure your resume is easy to read with clear section headers.")
    suggestions.append("Quantify your achievements (e.g., 'Improved efficiency by 20%').")
    
    return suggestions
