pipeline {
    agent any

    options {
        skipDefaultCheckout(true)
    }

    stages {
        stage('Checkout') {
            steps {
                deleteDir()
                git branch: 'main',
                    url: 'https://github.com/zmd35211-stack/cloudcart.git'
            }
        }

        stage('Python Setup') {
            steps {
                sh '''
                    python3 -m venv venv
                    venv/bin/pip install --upgrade pip
                    venv/bin/pip install -r backend/requirements.txt
                '''
            }
        }

        stage('Run Tests') {
            steps {
                sh '''
                    cd backend
                    ../venv/bin/pytest -v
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
                    docker rm -f cloudcart-container 2>/dev/null || true

                    docker run -d \
                        --name cloudcart-container \
                        --restart unless-stopped \
                        --publish 8000:8000 \
                        --memory 512m \
                        --cpus 1.0 \
                        --env DATABASE_URL=sqlite:////data/cloudcart.db \
                        --volume cloudcart_cloudcart_data:/data \
                        cloudcart-api:latest
                '''
            }
        }

        stage('Verify Deployment') {
            steps {
                sh '''
                    for i in $(seq 1 15); do
                        STATUS=$(docker inspect \
                            --format='{{.State.Health.Status}}' \
                            cloudcart-container 2>/dev/null || true)

                        if [ "$STATUS" = "healthy" ]; then
                            echo "CloudCart deployment is healthy!"
                            exit 0
                        fi

                        sleep 2
                    done

                    docker logs cloudcart-container
                    exit 1
                '''
            }
        }
    }
}
