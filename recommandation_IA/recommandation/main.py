import requests
from fastapi import FastAPI, HTTPException
from difflib import SequenceMatcher

app = FastAPI()

# URL de l'API Spring pour récupérer les cours
SPRING_API_URL_COURSES = "http://localhost:8005/api/courses"
SPRING_API_URL_USER_BY_EMAIL = "http://localhost:8005/api/user/getByEmail/{}"

# Fonction de normalisation (pour ignorer espaces, majuscules, tirets, etc.)
def normalize(text):
    return text.lower().replace(" ", "").replace("-", "")

# Fonction pour récupérer les cours depuis l'API Spring
def load_courses_from_spring():
    response = requests.get(SPRING_API_URL_COURSES)
    if response.status_code == 200:
        courses_data = response.json()
        return [
            {
                "id": c["id"],
                "title": c["fullname"],
                "description": c.get("summary", "")
            }
            for c in courses_data
        ]
    else:
        raise HTTPException(status_code=500, detail="Erreur lors de la récupération des cours")

# Fonction pour récupérer les données utilisateur depuis Spring Boot
def get_user_by_email(email: str):
    response = requests.get(SPRING_API_URL_USER_BY_EMAIL.format(email))
    if response.status_code == 200:
        return response.json()
    return None

# Fonction pour calculer la similarité entre les compétences manquantes et les cours
def score_similarity(missing_skills, course_keywords):
    matches = []
    for skill in missing_skills:
        for keyword in course_keywords:
            ratio = SequenceMatcher(None, normalize(skill), normalize(keyword)).ratio()
            if ratio > 0.6:  # seuil ajustable
                matches.append(skill)
                break
    return matches

@app.get("/recommend/{email}")
def recommend_courses(email: str):
    # Récupération utilisateur
    user = get_user_by_email(email)
    if user is None:
        raise HTTPException(status_code=404, detail="Utilisateur non trouvé")

    user_skills = user.get("skills", [])

    # Chargement du dataset des compétences requises
    import pandas as pd
    df = pd.read_csv("recommandation\jobs_projects_300.csv")  # fichier de référence
    all_required_skills = set()
    for skills in df["required_skills"]:
        if pd.notna(skills):
            all_required_skills.update(skill.strip().lower() for skill in skills.split(","))

    # Compétences manquantes
    missing_skills = list(set(all_required_skills) - set(s.lower() for s in user_skills))

    # Chargement des cours
    courses = load_courses_from_spring()

    recommandations = []
    for course in courses:
        name = course.get("title", "")
        summary = course.get("description", "")
        course_keywords = (name + " " + summary).split()

        matched_skills = score_similarity(missing_skills, course_keywords)

        if matched_skills:
            recommandations.append({
                "course": name,
                "matched_skills": matched_skills,
                "score": len(matched_skills)
            })

    recommandations = sorted(recommandations, key=lambda x: x["score"], reverse=True)

    return {
        "email": email,
        "skills_utilisateur": user_skills,
        "competences_manquantes": missing_skills,
        "courses": courses,
        "formations_recommandees": recommandations
    }

@app.get("/test/{email}")
def test(email: str):
    return {"message": f"Recommandation pour {email}"}
