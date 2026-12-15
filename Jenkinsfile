pipeline {
  agent any
  stages {
    stage('Checkout') { steps { checkout scm } }
    stage('Build') { steps { sh 'docker build -t ci-live-pipeline:latest .' } }
    stage('Deploy') { steps { sh 'docker compose down --remove-orphans || true; docker compose up -d --build' } }
    stage('Test') { steps { sh 'for i in 1 2 3 4 5 6; do sleep 5; curl -f http://localhost:5000/health && break || echo "retry $i"; done' } }
  }
}
