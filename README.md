# SkillAlign AI

## Overview
SkillAlign AI is a local-first, AI-powered tool designed to help students and job seekers understand how well their resume matches a job description. It identifies skill gaps and provides actionable, soft-guidance suggestions to improve their chances of selection.

## Features
- **Resume Parsing:** Supports PDF and Text inputs.
- **Match Score:** Calculates a percentage match based on Cosine Similarity (TF-IDF).
- **Skill Gap Analysis:** Identifies missing technical skills.
- **Smart Suggestions:** Provides non-judgmental, actionable advice.
- **Privacy Focused:** Runs entirely locally; no data is stored or sent to the cloud.

## Installation
1.  Clone the repository.
2.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```
3.  Run the application:
    ```bash
    streamlit run app.py
    ```

## Tech Stack
-   **Frontend:** Streamlit
-   **Backend:** Python
-   **NLP:** Scikit-learn, NLTK
