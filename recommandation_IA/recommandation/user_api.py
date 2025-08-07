from recommandation.database import SessionLocal
from recommandation.model import User

import requests

def get_user_by_email(email: str):
    try:
        url = f"http://localhost:8005/api/user/getByEmail/{email}"
        response = requests.get(url)
        response.raise_for_status()
        return response.json()  # le user en JSON
    except requests.RequestException as e:
        print(f"Erreur lors de la récupération de l'utilisateur: {e}")
        return None

