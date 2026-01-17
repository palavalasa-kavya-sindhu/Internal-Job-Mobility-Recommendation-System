from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def recommend_job(employee_skills, jobs):
    texts = [employee_skills] + [job["required_skills"] for job in jobs]

    vectorizer = TfidfVectorizer()
    tfidf = vectorizer.fit_transform(texts)

    scores = cosine_similarity(tfidf[0:1], tfidf[1:])[0]

    best_index = scores.argmax()
    best_score = scores[best_index] * 100

    return jobs[best_index], best_score
