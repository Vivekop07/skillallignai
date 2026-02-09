
import sys
import os

# Ensure we can import from utils
sys.path.append(os.getcwd())

from utils.text_processing import clean_text
from utils.skill_extraction import extract_skills, identify_missing_skills
from utils.matching import calculate_match_score

def test_backend():
    print("Testing Backend Logic...")
    
    # 1. Test Text Cleaning
    raw_text = "I am a Python Developer with experience in C++ and Node.js!"
    cleaned = clean_text(raw_text)
    print(f"Cleaned Text: '{cleaned}'")
    assert "python" in cleaned
    assert "c++" in cleaned
    assert "node.js" in cleaned
    
    # 2. Test Skill Extraction
    skills = extract_skills(cleaned)
    print(f"Extracted Skills: {skills}")
    assert "python" in skills
    assert "c++" in skills
    assert "node.js" in skills
    
    # 3. Test Missing Skills
    jd_text = "We need a Python developer who knows Docker and Kubernetes."
    cleaned_jd = clean_text(jd_text)
    jd_skills = extract_skills(cleaned_jd)
    print(f"JD Skills: {jd_skills}")
    
    missing = identify_missing_skills(skills, jd_skills)
    print(f"Missing Skills: {missing}")
    assert "docker" in missing
    assert "kubernetes" in missing
    assert "python" not in missing
    
    # 4. Test Match Score
    score = calculate_match_score(cleaned, cleaned_jd)
    print(f"Match Score: {score}%")
    assert score > 0
    
    print("\nALL TESTS PASSED!")

if __name__ == "__main__":
    test_backend()
