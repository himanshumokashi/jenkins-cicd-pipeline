
pipeline {
    agent any

    environment {
        DOCKER_IMAGE = 'himanshumokashi/flask-cicd-app'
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
                    . venv/bin/activate
                    pip install -r app/requirements.txt
                '''
            }
        }

        stage('Test') {
            steps {
                sh '''
                    . venv/bin/activate
                    python -c "from app.app import app; assert app.test_client().get('/health').status_code == 200"
                '''
            }
        }

        stage('Build Docker Image') {
            steps {
                sh '''
                    docker build -t ${DOCKER_IMAGE}:${IMAGE_TAG} .
                '''
            }
        }

        stage('Push to Docker Hub') {
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'dockerhub-cred',
                    usernameVariable: 'DOCKER_USER',
                    passwordVariable: 'DOCKER_TOKEN'
                )]) {
                    sh '''
                        echo "$DOCKER_TOKEN" | docker login \
                            -u "$DOCKER_USER" --password-stdin
                        docker push ${DOCKER_IMAGE}:${IMAGE_TAG}
                        docker logout
                    '''
                }
            }
        }

        
stage('Deploy to EC2 using Ansible') {
    steps {
        withCredentials([
            sshUserPrivateKey(
                credentialsId: 'ec2-ssh-key-v3',
                keyFileVariable: 'SSH_KEY',
                usernameVariable: 'SSH_USER'
            )
        ]) {
            sh '''
                set -e

                chmod 600 "$SSH_KEY"

                cd ansible

                echo "Checking Ansible inventory..."

                ansible-inventory -i inventory.ini --list | python3 -c "import json,sys; data=json.load(sys.stdin); hosts=data.get('webservers',{}).get('hosts',[]); assert hosts, 'No hosts found in webservers inventory'"

                echo "Inventory validation successful!"

                ansible-playbook \
                    -i inventory.ini \
                    playbook.yml \
                    --private-key "$SSH_KEY" \
                    -e "image_name=${DOCKER_IMAGE}:${IMAGE_TAG}" \
                    -e "ansible_user=${SSH_USER}"
            '''
        }
    }
}

    }

    post {
        success {
            echo 'Build and EC2 deployment completed successfully!'
        }
        failure {
            echo 'Pipeline failed. Check Console Output.'
        }
    }
}
