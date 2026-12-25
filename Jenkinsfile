pipeline {
  agent any
  environment { DOCKERHUB_CREDENTIALS = credentials('dockerhub-creds') }
  stages {
    stage('Checkout') { steps { checkout scm } }
    stage('Install Dependencies') {
      steps {
        bat 'py -3.12 -m venv venv'
        bat 'venv\\Scripts\\python -m pip install -r requirements.txt'
      }
    }
    stage('Test') { steps { bat 'venv\\Scripts\\python -m pytest -q' } }
    stage('Docker Build') {
      steps {
        bat 'docker build -t %DOCKERHUB_CREDENTIALS_USR%/devops-app:%BUILD_NUMBER% -t %DOCKERHUB_CREDENTIALS_USR%/devops-app:latest .'
      }
    }
    stage('Docker Push') {
      steps {
        bat 'echo %DOCKERHUB_CREDENTIALS_PSW%| docker login -u %DOCKERHUB_CREDENTIALS_USR% --password-stdin'
        bat 'docker push %DOCKERHUB_CREDENTIALS_USR%/devops-app:%BUILD_NUMBER%'
        bat 'docker push %DOCKERHUB_CREDENTIALS_USR%/devops-app:latest'
        bat 'docker logout'
      }
    }
    stage('Deploy') {
      steps {
        bat 'set "DOCKERHUB_USERNAME=%DOCKERHUB_CREDENTIALS_USR%"&& docker compose up -d --build'
      }
    }
    stage('Verify') {
      steps {
        sleep 10
        bat 'docker ps --filter name=devops-app'
        bat 'curl.exe -f http://localhost:5000/health'
      }
    }
  }
}