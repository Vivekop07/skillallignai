import re

# A basic list of technical skills for demonstration.
# In a real application, this should be much larger or loaded from an external source.
# Categorized for better potential future use, but currently flattened.
SKILL_DB = [
    # Programming Languages
    "python", "java", "c++", "c#", "javascript", "typescript", "ruby", "php", "swift", "kotlin", "go", "rust",
    # Web Development
    "html", "css", "react", "angular", "vue", "node.js", "django", "flask", "spring boot", "asp.net", "laravel",
    # Data Science & AI
    "machine learning", "deep learning", "nlp", "tensorflow", "pytorch", "scikit-learn", "pandas", "numpy", "matplotlib", "seaborn", "data analysis", "sql", "nosql",
    # Cloud & DevOps
    "aws", "azure", "google cloud", "docker", "kubernetes", "jenkins", "git", "ci/cd", "terraform", "ansible",
    # Database
    "mysql", "postgresql", "mongodb", "redis", "oracle", "sqlite",
    # Other
    "api", "rest", "graphql", "agile", "scrum"
]

def extract_skills(text):
    """
    Extracts known skills from the given text.
    """
    found_skills = set()
    
    # Simple keyword matching. 
    # Note: This approach has limitations (e.g. "Go" usually matches common word "go").
    # Ideally, we'd use Named Entity Recognition (NER), but for this simple version, regex is used.
    
    for skill in SKILL_DB:
        # Use word boundaries to avoid partial matches (e.g., "java" in "javascript")
        # unless the skill contains special chars (like c++, c#) which regex word boundaries might miss depending on engine
        
        # Escape special characters for regex
        escaped_skill = re.escape(skill)
        
        # Determine pattern based on skill content
        if any(c in skill for c in ['+', '#', '.']):
             pattern = r'(?:^|\s)' + escaped_skill + r'(?:$|\s)'
        else:
             pattern = r'\b' + escaped_skill + r'\b'
            
        if re.search(pattern, text, re.IGNORECASE):
            found_skills.add(skill)
            
    return list(found_skills)

def identify_missing_skills(resume_skills, jd_skills):
    """
    Identifies skills present in the Job Description but missing from the Resume.
    """
    resume_set = set(resume_skills)
    jd_set = set(jd_skills)
    
    missing = list(jd_set - resume_set)
    return missing
