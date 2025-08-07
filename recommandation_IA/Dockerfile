# Utilise une image officielle Python
FROM python:3.10-slim

# Définir le répertoire de travail
WORKDIR /app/recommandation

# Copier les fichiers
COPY . /app

# Installer les dépendances
RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir fastapi uvicorn pandas requests

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Exposer le port de l'application
EXPOSE 8000

# Lancer l'application avec uvicorn
CMD ["uvicorn", "recommandation.main:app", "--host", "0.0.0.0", "--port", "8000"]
