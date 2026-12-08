# Automated Flask Application Deployment Using Jenkins, Docker, Ansible & AWS EC2

## 1. Project Overview

I built this project to learn how application deployment works in a real DevOps environment.

The project automates the deployment of a Python Flask application using Jenkins, Docker, Ansible and AWS EC2.

Whenever I push code to my GitHub repository, a webhook triggers Jenkins. Jenkins checks out the latest code, installs dependencies, performs an application health test, builds a Docker image and pushes it to Docker Hub.

After that, Ansible connects to my AWS EC2 instance through SSH, pulls the updated Docker image and deploys the application.

This project helped me understand how different DevOps tools work together to automate application deployment.

## 2. Project Architecture

```text
Developer
    |
    | Git Push
    v
GitHub Repository
    |
    | GitHub Webhook
    v
Jenkins CI/CD Pipeline
    |
    |-- Checkout Source Code
    |-- Install Dependencies
    |-- Run Application Test
    |-- Build Docker Image
    |-- Push Image to Docker Hub
    |
    v
Docker Hub
    |
    | Pull Latest Image
    v
Ansible
    |
    | SSH Connection
    v
AWS EC2 Instance
    |
    |-- Pull Docker Image
    |-- Stop Old Container
    |-- Start New Container
    |
    v
Flask Application
    |
    v
HTTP Port 80
```

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| AWS EC2 | Hosting the Flask application |
| AWS Security Groups | Controlling network access |
| Git & GitHub | Source code management |
| GitHub Webhooks | Triggering Jenkins automatically |
| Jenkins | Automating the CI/CD pipeline |
| Docker | Containerizing the application |
| Docker Hub | Storing Docker images |
| Ansible | Automating EC2 deployment |
| Python | Application development |
| Flask | Web application framework |
| Ubuntu Linux | Development and server environment |
| SSH | Secure server communication |

## 4. Project Structure

```text
jenkins-cicd-pipeline/
│
├── app/
│   ├── app.py
│   └── requirements.txt
│
├── ansible/
│   ├── inventory.ini
│   └── playbook.yml
│
├── screenshots/
│
├── Dockerfile
├── Jenkinsfile
├── .dockerignore
├── .gitignore
└── README.md
```

## 5. How the CI/CD Pipeline Works

### Step 1: GitHub Repository

I maintain the Flask application source code in GitHub.

Whenever I push changes to the `main` branch, GitHub sends a webhook notification to Jenkins.

### Step 2: Jenkins Pipeline Trigger

Jenkins receives the webhook notification and automatically starts the configured pipeline.

### Step 3: Source Code Checkout

Jenkins downloads the latest source code from my GitHub repository.

### Step 4: Install Dependencies

Jenkins installs the Python packages required by the application.

```bash
pip install -r app/requirements.txt
```

### Step 5: Application Testing

I use a Flask test client to verify that the health endpoint returns HTTP 200.

```bash
python -c "from app.app import app; assert app.test_client().get('/health').status_code == 200"
```

### Step 6: Docker Image Build

Jenkins builds a Docker image using the project's Dockerfile.

Image naming format:

```text
himanshumokashi/flask-cicd-app:<BUILD_NUMBER>
```

Using the Jenkins build number helps identify different application image versions.

### Step 7: Push Image to Docker Hub

Jenkins authenticates with Docker Hub using credentials stored in Jenkins Credentials.

After successful authentication, Jenkins pushes the newly created image to Docker Hub.

### Step 8: Deployment Using Ansible

Ansible connects to my AWS EC2 instance through SSH.

The deployment playbook performs the following operations:

- Checks that Docker is available and running.
- Pulls the required Docker image.
- Stops the previous application container.
- Removes the old container.
- Starts the updated application container.
- Maps EC2 port 80 to container port 5000.

### Step 9: Application Verification

After deployment, I verify the application using its health endpoint.

```bash
curl http://<EC2-PUBLIC-IP>/health
```

Example response:

```json
{
  "application": "Devops CI/CD Demo",
  "status": "healthy",
  "version": "3.0"
}
```

The displayed version depends on the deployed application image.

## 6. Docker Configuration

The application is packaged using a Python Docker image.

**Dockerfile**

```dockerfile
FROM python:3.12-slim

WORKDIR /app

COPY app/requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY app/ .

EXPOSE 5000

CMD ["python", "app.py"]
```

The Flask application listens on port 5000 inside the container.

The container port is mapped to EC2 port 80 during deployment.

## 7. Ansible Configuration

Ansible is used to automate application deployment on the EC2 instance.

**Inventory file: `ansible/inventory.ini`**

```ini
[webservers]
<EC2-PUBLIC-IP> ansible_user=ubuntu ansible_python_interpreter=/usr/bin/python3
```

The inventory file tells Ansible which EC2 instance it needs to manage.

Ansible uses SSH authentication to connect to the server and execute the deployment playbook.

Run the playbook using:

```bash
ansible-playbook -i ansible/inventory.ini ansible/playbook.yml
```

## 8. Security Implementation

I followed these security practices during project implementation:

- Stored Docker Hub credentials in Jenkins Credentials.
- Stored the EC2 SSH private key in Jenkins Credentials.
- Restricted SSH access through AWS Security Group inbound rules.
- Used SSH host key verification to verify the EC2 server.
- Added sensitive files and private keys to `.gitignore`.
- Avoided hardcoding passwords and private keys in the Jenkinsfile.
- Used separate credentials for Docker Hub and EC2 access.

## 9. Troubleshooting and Issues Resolved

During implementation, I encountered several issues while connecting Jenkins, Ansible and AWS EC2.

Here are some of the problems I resolved:

| No. | Problem | Cause | Solution |
|---|---|---|---|
| 1 | Ansible inventory not parsed | Inventory file was missing or incorrectly configured | Created and validated `inventory.ini` |
| 2 | SSH connection timed out | EC2 Security Group allowed an outdated public IP | Updated the SSH inbound rule with the current allowed IP |
| 3 | SSH host key verification failed | Jenkins did not trust the EC2 host key | Verified and added the EC2 host key to `known_hosts` |
| 4 | Jenkins deployment authentication failed | SSH credentials were incorrectly configured | Configured Jenkins SSH Credentials |
| 5 | Old application container was running | Previous container was not replaced | Used Ansible to stop and replace the old container |

These troubleshooting experiences helped me understand SSH connectivity, AWS networking, Jenkins credentials and automated Docker deployment.

## 10. Useful Commands

**Check running Docker containers**

```bash
docker ps -a
```

**List Docker images**

```bash
docker images
```

**Test SSH connectivity**

```bash
ssh -i ~/.ssh/TRIAL.pem ubuntu@<EC2-PUBLIC-IP>
```

**Test Ansible connectivity**

```bash
ansible webservers -i ansible/inventory.ini -m ping --private-key ~/.ssh/TRIAL.pem
```

**Check application health**

```bash
curl http://<EC2-PUBLIC-IP>/health
```

**Check Git status**

```bash
git status
```

## 11. How to Run the Project

### Prerequisites

- AWS account
- Ubuntu/Linux environment
- Git and GitHub
- Jenkins
- Docker
- Ansible
- Docker Hub account
- AWS EC2 Ubuntu instance
- SSH key pair

### Step 1: Clone the Repository

```bash
git clone https://github.com/himanshumokashi/jenkins-cicd-pipeline.git

cd jenkins-cicd-pipeline
```

### Step 2: Configure AWS EC2

Launch an Ubuntu EC2 instance.

Configure its Security Group:

| Type | Port | Source |
|---|---|---|
| SSH | 22 | Trusted Jenkins deployment source |
| HTTP | 80 | 0.0.0.0/0 |

Restrict SSH access to the appropriate trusted source IP or network.

### Step 3: Configure Jenkins Credentials

Create the following credentials in Jenkins:

| Credential ID | Purpose |
|---|---|
| `dockerhub-creds` | Docker Hub authentication |
| `ec2-ssh-key-v3` | EC2 SSH private key |

### Step 4: Configure GitHub Webhook

Configure a GitHub webhook to send push events to the Jenkins endpoint.

For locally hosted Jenkins, use a secure public tunnel during development so GitHub can reach Jenkins.

### Step 5: Configure Ansible Inventory

Update `ansible/inventory.ini` with the EC2 public IP address and SSH username.

### Step 6: Configure Jenkins Pipeline

Create a Jenkins Pipeline job connected to the GitHub repository.

Configure the `main` branch and enable the GitHub webhook trigger.

### Step 7: Trigger Deployment

Push a code change to GitHub.

The webhook should trigger Jenkins, and the pipeline should automatically build, test, publish and deploy the application.

### Step 8: Verify Deployment

Access the application:

```text
http://<EC2-PUBLIC-IP>/health
```

Check that the application returns a healthy response.

## 12. Project Results

Through this project, I successfully worked with the following DevOps workflow:

- Connected GitHub with Jenkins using webhooks.
- Automated application testing through Jenkins.
- Built Docker images using a Jenkins pipeline.
- Published Docker images to Docker Hub.
- Configured Jenkins Credentials for secure authentication.
- Used Ansible to automate deployment on AWS EC2.
- Troubleshot SSH connectivity and authentication problems.
- Verified application deployment using the Flask health endpoint.

## 13. What I Learned

This project gave me practical experience with several DevOps tools.

Some important things I learned:

- How GitHub webhooks trigger Jenkins pipelines.
- How Jenkins automates application builds and deployment.
- How Docker images and containers work.
- How Ansible manages remote Linux servers.
- How AWS Security Groups control network access.
- How SSH authentication and host key verification work.
- How to troubleshoot deployment failures.
- How to verify an application after deployment.

## 14. GitHub Repository

**Project:** Automated Flask Application Deployment Using Jenkins CI/CD

**Repository:** https://github.com/himanshumokashi/jenkins-cicd-pipeline

I developed this project as part of my hands-on DevOps learning to understand CI/CD automation and cloud application deployment.


Screenshots-
![Jenkins Successful Pipeline](image-1.png)
![AWS EC2 Instance](image-2.png)
![Docker Hub Images](image-3.png)
![Application Health Check](image-4.png)