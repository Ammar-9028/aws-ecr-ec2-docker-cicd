# AWS ECR + EC2 Docker CI/CD Pipeline

An end-to-end DevOps project that automates Docker image building, pushing to Amazon ECR, and deploying the application on an AWS EC2 instance using GitHub Actions.

## Project Overview

This project demonstrates an automated CI/CD pipeline using GitHub Actions, Docker, Amazon Elastic Container Registry (ECR), and Amazon EC2.

Whenever code is pushed to the `main` branch, GitHub Actions automatically builds the Docker image, pushes it to Amazon ECR, and deploys the latest application container to an EC2 instance through SSH.

## Architecture

![AWS Docker CI/CD Architecture](./screenshots/Architecture.png..png)

## Technologies Used

- AWS EC2
- Amazon ECR
- Docker
- GitHub Actions
- Git and GitHub
- Linux (Ubuntu)
- Python Flask
- SSH
- AWS CLI

## CI/CD Workflow

1. Developer pushes code to the GitHub repository.
2. GitHub Actions workflow is triggered automatically.
3. The source code is checked out.
4. AWS credentials are configured using GitHub Secrets.
5. GitHub Actions authenticates with Amazon ECR.
6. Docker image is built from the Dockerfile.
7. The Docker image is pushed to Amazon ECR with the Git commit SHA as its tag.
8. GitHub Actions connects to the EC2 instance using SSH.
9. EC2 authenticates with Amazon ECR and pulls the new image.
10. The previous application container is removed.
11. A new Docker container is started with the updated image.
12. The application becomes accessible through the EC2 public IP on port `5000`.

## Project Structure

```text
aws-ecr-ec2-docker-cicd/
│
├── .github/
│   └── workflows/
│       └── main.yml
│
├── screenshots/
│   ├── Architecture.png
│   └── .gitkeep
│
├── app.py
├── Dockerfile
├── requirements.txt
└── README.md
```

## AWS Configuration

### 1. Amazon ECR

Created an ECR repository to store Docker images.

ECR Repository Name:

`docker-pro-f`

AWS Region:

`us-east-2`

### 2. Amazon EC2

Created an Ubuntu EC2 instance to host and run the Docker container.

Installed and configured:

- Docker
- AWS CLI
- SSH access

### 3. GitHub Secrets

Configured the following GitHub repository secrets:

| Secret Name | Purpose |
|---|---|
| `AWS_ACCESS_KEY_ID` | AWS access key |
| `AWS_SECRET_ACCESS_KEY` | AWS secret access key |
| `IPADDRESS` | EC2 public IP address |
| `KEY` | EC2 SSH private key |

**Note:** These secrets are stored securely in GitHub Actions and are not hardcoded in the source code.

## GitHub Actions Pipeline

The workflow automatically performs the following operations:

- Checkout source code
- Configure AWS credentials
- Login to Amazon ECR
- Build Docker image
- Push image to ECR
- Connect
