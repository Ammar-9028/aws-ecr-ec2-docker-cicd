# AWS Docker CI/CD Pipeline using GitHub Actions, Amazon ECR & EC2

![Project Banner](screenshots/Architecture.png)

## Project Overview

This project demonstrates an automated Docker CI/CD pipeline using GitHub Actions, Amazon Elastic Container Registry (ECR), and AWS EC2.

Whenever a developer pushes code to the GitHub `main` branch, GitHub Actions automatically builds a Docker image, pushes it to Amazon ECR, and deploys the application to an Ubuntu EC2 instance using SSH.

The application runs inside a Docker container and is accessible through the EC2 public IP.

## Architecture

![AWS Docker CI/CD Architecture](screenshots/Architecture.png)

### Deployment Flow

1. Developer pushes code to GitHub.
2. GitHub Actions automatically triggers the workflow.
3. GitHub Actions checks out the source code.
4. AWS credentials are configured using GitHub Secrets.
5. GitHub Actions authenticates with Amazon ECR.
6. Docker builds the application image.
7. The image is tagged using the Git commit SHA.
8. The Docker image is pushed to Amazon ECR.
9. GitHub Actions connects to the EC2 instance using SSH.
10. EC2 authenticates with ECR and pulls the new image.
11. The previous Docker container is removed.
12. A new container is started with the latest application image.

## Technologies Used

- **Cloud Platform:** Amazon Web Services (AWS)
- **Compute:** Amazon EC2 (Ubuntu)
- **Containerization:** Docker
- **Container Registry:** Amazon ECR
- **CI/CD:** GitHub Actions
- **Version Control:** Git and GitHub
- **Programming:** Python
- **Web Framework:** Flask
- **Remote Deployment:** SSH
- **Access Management:** AWS IAM and GitHub Secrets

## Project Configuration

| Component | Configuration |
|---|---|
| AWS Region | us-east-2 |
| ECR Repository | docker-pro-f |
| EC2 Operating System | Ubuntu |
| Docker Container | ammar-app |
| Application Port | 5000 |
| Deployment Trigger | Push to main |

## Repository Structure

```text
aws-ecr-ec2-docker-cicd/
│
├── .github/
│   └── workflows/
│       └── deploy.yml
│
├── screenshots/
│   ├── Architecture.png
│   └── (Project screenshots)
│
├── app.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── .gitignore
└── README.md
```

## CI/CD Pipeline Implementation

### 1. Source Code Management

The application source code is maintained in GitHub.

A push to the `main` branch triggers the GitHub Actions workflow.

### 2. Docker Image Build

GitHub Actions checks out the repository and builds the Docker image using the Dockerfile.

### 3. Amazon ECR Integration

The generated Docker image is tagged with the Git commit SHA and pushed to the private Amazon ECR repository.

### 4. Automated EC2 Deployment

GitHub Actions connects to the Ubuntu EC2 instance through SSH.

The deployment script:
- Authenticates with Amazon ECR.
- Pulls the latest Docker image.
- Removes the previous application container.
- Starts a new container.

### 5. Application Verification

The deployed Flask application is accessed through the EC2 public IP on port 5000.

## Run the Application Locally

Build the Docker image:

```bash
docker build -t docker-pro-f .
```

Run the container:

```bash
docker run -d -p 5000:5000 --name ammar-app docker-pro-f
```

Check running containers:

```bash
docker ps
```

Open the application:

```text
http://localhost:5000
```

Stop and remove the container:

```bash
docker rm -f ammar-app
```

## AWS Resources Required

- Amazon EC2 Ubuntu instance.
- Private Amazon ECR repository.
- AWS IAM permissions for ECR access.
- AWS CLI installed on EC2.
- Docker installed and configured on EC2.
- EC2 Security Group allowing application traffic on TCP port 5000.

## GitHub Actions Secrets

The following GitHub repository secrets are configured:

| Secret | Purpose |
|---|---|
| AWS_ACCESS_KEY_ID | AWS authentication |
| AWS_SECRET_ACCESS_KEY | AWS authentication |
| IPADDRESS | EC2 public IP address |
| KEY | EC2 SSH private key |

**Security Note:** Never commit AWS credentials or private SSH keys to GitHub. Use least-privilege IAM permissions, rotate exposed credentials, and consider GitHub OIDC for improved authentication without long-lived AWS access keys.

## Project Screenshots

The following screenshots demonstrate the actual project implementation.

1. GitHub Actions Workflow – Successful pipeline execution.
2. Amazon ECR – Docker image successfully pushed.
3. EC2 Terminal – Docker container running.
4. Web Application – Successfully deployed Flask application.

*Screenshots will be added to the `screenshots/` directory.*

## Key Learnings

- Implemented an automated CI/CD pipeline.
- Built and managed Docker images.
- Integrated GitHub Actions with AWS.
- Pushed and pulled Docker images using Amazon ECR.
- Automated application deployment on EC2 using SSH.
- Managed Docker containers on Ubuntu.
- Worked with AWS IAM and GitHub Secrets.
- Troubleshot Docker build, image naming, and deployment errors.

## Project Outcome

Successfully implemented an automated Docker deployment pipeline where a GitHub code push triggers image creation, ECR image publishing, and application deployment on an AWS EC2 instance.

This project demonstrates practical experience with Docker, AWS, GitHub Actions, CI/CD automation, and cloud deployment.

## Author

**Mohammed Ammar Iqbal Ahmed**

GitHub: [Ammar-9028](https://github.com/Ammar-9028)

Project Repository: [AWS Docker CI/CD Pipeline](https://github.com/Ammar-9028/aws-ecr-ec2-docker-cicd)
