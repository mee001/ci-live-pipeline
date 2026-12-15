pipeline {
  agent any
  stages {
    stage('Checkout') { steps { checkout scm } }
    stage('Build') { steps { sh 'docker build -t ci-live-pipeline:latest .' } }
    stage('Deploy') { steps { sh 'docker compose down --remove-orphans || true; docker compose up -d --build' } }
    stage('Test') { steps { sh 'sleep 3 && curl -f http://localhost:5000/health' } }
  }
}
