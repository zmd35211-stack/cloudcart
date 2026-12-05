pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Python Setup') {
            steps {
                sh '''
                    python3 --version
                    python3 -m venv .venv
                    .venv/bin/pip install -r backend/requirements.txt
                '''
            }
        }

        stage('Run Tests') {
            steps {
                sh '''
                    PYTHONPATH=backend .venv/bin/pytest backend/tests -v
                '''
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t cloudcart-api:latest ./backend'
            }
        }

        stage('Deploy CloudCart') {
            steps {
                sh '''
                    docker compose up -d --no-deps cloudcart-api
                '''
            }
        }
    }

    post {
        success {
            echo 'CloudCart CI/CD deployment successful!'
        }
        failure {
            echo 'CloudCart CI/CD pipeline failed.'
        }
    }
}
