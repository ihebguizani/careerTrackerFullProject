from .similarity import compute_similarity

def get_top_recommendations(user_text, courses, top_k=3):
    texts = [c["title"] + " " + c["description"] for c in courses]
    scores = compute_similarity(user_text, texts)
    ranked = sorted(zip(courses, scores), key=lambda x: x[1], reverse=True)
    return [{"id": c["id"], "title": c["title"], "score": float(s)} for c, s in ranked[:top_k]]
