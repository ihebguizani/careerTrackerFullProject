def enrich_course_keywords(course):
    mapping = {
        "java": ["java", "oop", "backend"],
        "springboot": ["spring", "springboot", "java", "microservices"],
        "ionic": ["ionic", "mobile", "angular", "capacitor"],
        "symfony": ["php", "symfony", "backend"],
        "django": ["django", "python", "backend"],
        "angular": ["angular", "typescript", "frontend"],
    }
    name = course.get("title", "").lower()
    keywords = mapping.get(name, [])
    summary = course.get("description", "")
    return (name + " " + summary + " " + " ".join(keywords)).split()
