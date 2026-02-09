import re
import PyPDF2
from io import BytesIO

def extract_text_from_pdf(uploaded_file):
    """
    Extracts text from a PDF file uploaded via Streamlit.
    """
    try:
        pdf_reader = PyPDF2.PdfReader(uploaded_file)
        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text() or ""
        return text
    except Exception as e:
        return f"Error reading PDF: {e}"

def clean_text(text):
    """
    Cleans text by removing special characters, multiple spaces, and lowercasing.
    """
    if not text:
        return ""
    
    # Lowercase
    text = text.lower()
    
    # Remove special characters (keep only alphanumeric and spaces)
    # Allow some common characters like +, # (C++, C#), . (.NET)
    text = re.sub(r'[^a-z0-9\s+#.]', '', text)
    
    # Remove extra whitespace
    text = re.sub(r'\s+', ' ', text).strip()
    
    return text
