pipeline{
    agent any

    environment {
        IMAGE_NAME = 'himanshumokashi/flask-cicd-app'
        IMAGE_TAG = "${BUILD_NUMBER}"
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Install Dependencies') {
             steps {
                     sh '''
                 python3 -m venv venv
                 venv/bin/pip install -r app/requirements.txt
                 '''
                }
        }

        stage('Run Tests') {
             steps {
                sh '''
            PYTHONPATH=app venv/bin/python -c "from app import app; client = app.test_client(); response = client.get('/health'); assert response.status_code == 200"
             '''
             }
        }

        stage('Build Docker Image') {
            steps {
                sh '''
                 docker build -t ${IMAGE_NAME}:${IMAGE_TAG} .
                '''
            }
        }

        stage('Push to Docker Hub') {
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'dockerhub-cred', 
                    usernameVariable: 'DOCKER_USER', 
                    passwordVariable: 'DOCKER_TOKEN')]) {
                    sh '''
                     echo "$DOCKER_TOKEN" | docker login -u "$DOCKER_USER" --password-stdin
                     docker push ${IMAGE_NAME}:${IMAGE_TAG}

                     docker logout
                    '''
                }
            }
        }
}

post {
            success {
                echo 'CI/CD Pipeline completed successfully!'
            }
            failure {
                echo 'CI/CD Pipeline failed. Please check the console output.'
            }
        }

    }  