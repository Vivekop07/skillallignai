import streamlit as st
import time

# Import helper functions
from utils.text_processing import extract_text_from_pdf, clean_text
from utils.skill_extraction import extract_skills, identify_missing_skills
from utils.matching import calculate_match_score
from utils.suggestions import generate_suggestions

# Page Configuration
st.set_page_config(
    page_title="SkillAlign AI",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS for "Soft Guidance" Aesthetic
st.markdown("""
<style>
    /* Global Styles */
    .stApp {
        background-color: #0B0B0B;
        color: #E0E0E0;
        font-family: 'Inter', sans-serif;
    }
    
    /* Headers */
    h1, h2, h3 {
        color: #FFFFFF;
        font-weight: 600;
    }
    
    /* Buttons */
    .stButton>button {
        background-color: #00E5FF; /* Soft Teal */
        color: #000000;
        border-radius: 8px;
        border: none;
        padding: 10px 24px;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        background-color: #9EFFC6; /* Mint Green */
        box-shadow: 0 0 15px rgba(0, 229, 255, 0.4);
        transform: translateY(-2px);
    }
    
    /* Text Inputs & Areas */
    .stTextArea>div>div>textarea {
        background-color: #141414;
        color: #E0E0E0;
        border: 1px solid #2A2A2A;
        border-radius: 12px;
    }
    .stTextArea>div>div>textarea:focus {
        border-color: #00E5FF;
        box-shadow: 0 0 8px rgba(0, 229, 255, 0.2);
    }
    
    /* File Uploader */
    .stFileUploader>div>div>div>button {
        background-color: #1A1A1A;
        color: #E0E0E0;
        border: 1px solid #2A2A2A;
    }
    
    /* Cards / Containers */
    .css-1r6slb0 {
        background-color: #141414;
        border: 1px solid #2A2A2A;
        border-radius: 16px;
        padding: 20px;
        box-shadow: 0 4px 20px rgba(0,0,0,0.3);
    }
    
    /* Pill Tags */
    .skill-pill {
        display: inline-block;
        background-color: rgba(0, 229, 255, 0.1);
        border: 1px solid rgba(0, 229, 255, 0.3);
        border-radius: 20px;
        padding: 5px 12px;
        margin: 4px;
        font-size: 0.9em;
        color: #00E5FF;
    }
    
    /* Match Score Circle (Simplified CSS implementation) */
    .score-container {
        text-align: center;
        padding: 20px;
    }
    .score-value {
        font-size: 3em;
        font-weight: 700;
        color: #9EFFC6;
        text-shadow: 0 0 20px rgba(158, 255, 198, 0.4);
    }
    .score-label {
        color: #9A9A9A;
        font-size: 1.1em;
        margin-top: -10px;
    }
    
    /* Suggestions List */
    .suggestion-item {
        background-color: #1A1A1A;
        border-left: 3px solid #00E5FF;
        padding: 12px 16px;
        margin-bottom: 10px;
        border-radius: 0 8px 8px 0;
    }

</style>
""", unsafe_allow_html=True)

# Application Logic
def main():
    
    # --- Hero Section ---
    st.title("SkillAlign AI")
    st.markdown("""
    <div style="margin-bottom: 40px;">
        <h3 style="color: #9A9A9A; font-weight: 400;">Understand your job readiness — clearly.</h3>
        <p style="color: #666;">AI-powered resume analysis that highlights strengths and uncovers skill gaps.</p>
    </div>
    """, unsafe_allow_html=True)
    
    # --- Input Section ---
    with st.form("analysis_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("1. Your Resume")
            uploaded_file = st.file_uploader("Upload PDF", type=['pdf'])
            resume_text_area = st.text_area("Or paste resume text here", height=300)
            
        with col2:
            st.subheader("2. Job Description")
            jd_text = st.text_area("Paste the job description here", height=370)

        # --- Analyze Button ---
        analyze_clicked = st.form_submit_button("Analyze Alignment", use_container_width=True)
    
    # Process inputs after form submission
    resume_text = ""
    if uploaded_file is not None:
        with st.spinner("Reading PDF..."):
            resume_text = extract_text_from_pdf(uploaded_file)
            st.success("PDF uploaded successfully!")
    elif resume_text_area:
        resume_text = resume_text_area
    
    # --- Processing & Results ---
    if analyze_clicked:
        if not resume_text or not jd_text:
            st.warning("Please provide both a resume and a job description to proceed.")
        else:
            with st.spinner("Analyzing alignment..."):
                # Simulate processing time for better UX
                time.sleep(1.5)
                
                # 1. Clean Texts
                clean_resume = clean_text(resume_text)
                clean_jd = clean_text(jd_text)
                
                # 2. Extract Skills
                resume_skills = extract_skills(clean_resume)
                jd_skills = extract_skills(clean_jd)
                
                # 3. Calculate Match
                match_score = calculate_match_score(clean_resume, clean_jd)
                
                # 4. Identify Gaps
                missing_skills = identify_missing_skills(resume_skills, jd_skills)
                
                # 5. Generate Suggestions
                suggestions = generate_suggestions(missing_skills, match_score)
                
                # --- Display Results ---
                st.markdown("---")
                st.markdown("## Analysis Results")
                
                res_col1, res_col2 = st.columns([1, 2])
                
                with res_col1:
                    st.markdown("""
                    <div class="score-container">
                        <div class="score-value">{}%</div>
                        <div class="score-label">Match Score</div>
                    </div>
                    """.format(match_score), unsafe_allow_html=True)
                
                with res_col2:
                    st.markdown("### Missing Skills")
                    if missing_skills:
                        skill_html = ""
                        for skill in missing_skills:
                            skill_html += f'<span class="skill-pill">{skill}</span>'
                        st.markdown(skill_html, unsafe_allow_html=True)
                    else:
                        st.info("No major skills missing found based on our database!")

                st.markdown("### 💡 Guidance & Suggestions")
                for suggestion in suggestions:
                    st.markdown(f'<div class="suggestion-item">{suggestion}</div>', unsafe_allow_html=True)

if __name__ == "__main__":
    main()
