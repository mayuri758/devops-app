# Complete DevOps Project: Code to Production
Reference implementation based on the supplied presentation.

Stack: Python 3.11, Flask, HTML/CSS/Bootstrap, Git, GitHub, Jenkins, Pytest,
Docker, Docker Compose, Docker Hub and Gunicorn.

Local run:
1. python -m venv venv
2. Windows: .\venv\Scripts\Activate.ps1 | Linux: source venv/bin/activate
3. pip install -r requirements.txt
4. python app.py
Open http://localhost:5000 and http://localhost:5000/health.
Test: python -m pytest -q

Docker:
docker build -t devops-app:local .
docker run -d --name devops-app -p 5000:5000 devops-app:local
Compose: docker compose up -d --build

GitHub:
git init
git add .
git commit -m "Initial DevOps project"
git branch -M main
git remote add origin https://github.com/<username>/<repository>.git
git push -u origin main

Jenkins: use a Linux agent with Python 3, pip, Docker and Compose. Create a
Pipeline from SCM pointing to branch */main and script path Jenkinsfile.
Create a Username/password credential with ID dockerhub-creds; use Docker Hub
username and access token. Agent deploys on its own host at port 5000.

NOTICE: This is newly prepared reference source, not an original ZIP recovered
from the user. The presentation does not specify detailed business features;
this sample provides a home page and health endpoint for CI/CD demonstration.
