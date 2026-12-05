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
                    .venv/bin/python -m pip install --upgrade pip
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
    }

    post {
        success {
            echo 'CloudCart CI pipeline passed!'
        }
        failure {
            echo 'CloudCart CI pipeline failed. Check the logs.'
        }
    }
}
