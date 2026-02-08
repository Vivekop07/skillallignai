# Project Roadmap: SkillAlign AI

## Phase 1: Environment Setup & Foundation
- [ ] **Initialize Project Structure**
    - [ ] Create root drectory structure:
        - `app.py` (Main Streamlit app)
        - `utils/` (Helper modules)
        - `data/` (Sample data placeholder)
        - `requirements.txt`
        - `README.md`
- [ ] **Dependency Management**
    - [ ] Define dependencies in `requirements.txt`:
        - `streamlit`
        - `scikit-learn`
        - `nltk`
        - `PyPDF2` (for PDF parsing)
    - [ ] Create Python virtual environment (`venv`).
    - [ ] Install dependencies (`pip install -r requirements.txt`).

## Phase 2: NLP & Backend Logic (`utils/`)
- [ ] **Text Processing (`utils/text_processing.py`)**
    - [ ] Implement PDF text extraction function (`extract_text_from_pdf`).
    - [ ] Implement text cleaning function (lowercase, remove stopwords, punctuation cleaning).
- [ ] **Skill Extraction & Analysis (`utils/skill_extraction.py`)**
    - [ ] Create/Load a predefined list of technical skills (e.g., in a JSON file or python list).
    - [ ] Implement `extract_skills(text)` function using keyword matching against the predefined list.
    - [ ] Implement `identify_missing_skills(resume_skills, jd_skills)` logic.
- [ ] **Matching Logic (`utils/matching.py`)**
    - [ ] Implement TF-IDF Vectorizer setup.
    - [ ] Implement `calculate_match_score(resume_text, jd_text)` using Cosine Similarity.
    - [ ] Convert similarity score (0-1) to percentage (0-100).
- [ ] **Suggestion Generation (`utils/suggestions.py`)**
    - [ ] Implement rule-based logic to generate actionable "soft guidance" suggestions based on missing skills or formatting issues.

## Phase 3: Frontend Development (Streamlit)
- [ ] **UI Styling & Theme (`app.py` & Custom CSS)**
    - [ ] Configure Streamlit page config (Title, Icon, Layout).
    - [ ] Inject Custom CSS for "Soft Guidance" aesthetic:
        - [ ] Background: Deep Charcoal (`#0B0B0B`)
        - [ ] Accents: Soft Teal (`#00E5FF`) / Mint Green (`#9EFFC6`)
        - [ ] Fonts: Import Google Fonts (Satoshi/Inter/Roboto).
        - [ ] Styles for buttons, cards (glassmorphism), and text inputs.
- [ ] **Hero Section**
    - [ ] Implement minimal, calming header with title and mission statement.
- [ ] **Input Section**
    - [ ] Create a 2-column layout:
        - [ ] **Left:** Resume Input (File Uploader for PDF/Text + Text Area fallback).
        - [ ] **Right:** Job Description Input (Text Area).
    - [ ] Add "Analyze" button with hover effects.

## Phase 4: Integration & Logic Connection
- [ ] **Connect Frontend to Backend**
    - [ ] Trigger processing on "Analyze" click.
    - [ ] Add handling for empty inputs (show gentle warnings).
    - [ ] Show a loading spinner during processing.
- [ ] **Results Display**
    - [ ] **Match Score:** Display as a large, colored percentage (color-coded: distinct but not harsh).
    - [ ] **Missing Skills:** Render as "pill" tags.
    - [ ] **Suggestions:** Display as a clean, bulleted list of constructive advice.

## Phase 5: Testing & Refinement
- [ ] **Functional Testing**
    - [ ] Test with sample PDF resumes and various JDs.
    - [ ] Verify match scores change reasonably differences in inputs.
    - [ ] Ensure skills are correctly extracted.
- [ ] **UX/UI Polish**
    - [ ] Review text tone (ensure "Mentor" voice, not "Judge").
    - [ ] Check responsiveness (Desktop vs Mobile view).
    - [ ] Verify performance (Response time < 3s).
- [ ] **Final Review**
    - [ ] Ensure no data is saved to disk (Privacy check).
