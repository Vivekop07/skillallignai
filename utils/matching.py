from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def calculate_match_score(resume_text, jd_text):
    """
    Calculates the similarity score between resume and job description using TF-IDF and Cosine Similarity.
    """
    if not resume_text or not jd_text:
        return 0.0

    # Create a list of documents
    documents = [resume_text, jd_text]
    
    try:
        # Initialize TF-IDF Vectorizer
        tfidf_vectorizer = TfidfVectorizer().fit_transform(documents)
        
        # Calculate Cosine Similarity
        vectors = tfidf_vectorizer.toarray()
        similarity_matrix = cosine_similarity(vectors)
        
        # The similarity between document 0 (resume) and document 1 (jd)
        match_score = similarity_matrix[0][1]
        
        # Convert to percentage
        return round(match_score * 100, 2)
        
    except Exception as e:
        print(f"Error calculating match score: {e}")
        return 0.0
