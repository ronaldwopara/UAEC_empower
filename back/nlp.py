# core/nlp.py

# Modify this as required. 
# For keywords in determining severity, add more words to
# the list.

def analyze_severity(text):
    text = text.lower()
    high_keywords = ["fire", "attack", "injury", "explosion", "threat"]
    medium_keywords = ["delay", "crowd", "broken", "obstacle"]
    for word in high_keywords:
        if word in text:
            return "high"
    for word in medium_keywords:
        if word in text:
            return "medium"
    return "low"

def calculate_similarity(text1, text2):
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.metrics.pairwise import cosine_similarity

    vectorizer = TfidfVectorizer().fit([text1, text2])
    vectors = vectorizer.transform([text1, text2])
    return cosine_similarity(vectors[0], vectors[1])[0][0]
