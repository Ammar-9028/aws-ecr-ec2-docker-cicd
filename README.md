# AWS ECR + EC2 Docker CI/CD Pipeline

An end-to-end DevOps project that automates Docker image building, pushing to Amazon Elastic Container Registry (ECR), and deploying the application on an AWS EC2 instance using GitHub Actions.

## Project Overview

This project demonstrates an automated CI/CD pipeline using GitHub Actions, Docker, Amazon ECR, and Amazon EC2.

Whenever code is pushed to the `main` branch, GitHub Actions automatically builds a Docker image, pushes it to Amazon ECR, and deploys the updated application container to an Ubuntu EC2 instance through SSH.

## Architecture Diagram

![AWS Docker CI/CD Architecture](./screenshots/Architecture.png..png)

## Technologies Used

- AWS EC2
- Amazon ECR
- Docker
- GitHub Actions
- Git and GitHub
- Ubuntu Linux
- Python Flask
- AWS CLI
- SSH

## CI/CD Pipeline Workflow

1. Developer pushes code to the GitHub repository.
2. GitHub Actions workflow triggers automatically.
3. Source code is checked out.
4. AWS credentials are configured using GitHub Secrets.
5. GitHub Actions logs in to Amazon ECR.
6. Docker image is built using the Dockerfile.
7. Image is pushed to Amazon ECR with the Git commit SHA as its tag.
8. GitHub Actions connects to the EC2 instance using SSH.
9. EC2 authenticates with Amazon ECR.
10. The latest Docker image is pulled from ECR.
11. The previous application container is removed.
12. A new container is started with the updated image.
13. The application becomes accessible through the EC2 public IP on port `5000`.

## Project Structure

```text
aws-ecr-ec2-docker-cicd/
│
├── .github/
│   └── workflows/
│       └── main.yml
│
├── screenshots/
│   ├── Architecture.png..png
│   ├── GitHub-Actions-Success.png
│   ├── ECR-Docker-Image.png
│   ├── EC2-Instance-Running.png
│   ├── EC2-Docker-Container.png
│   └── Live-Application.png
│
├── app.py
├── Dockerfile
├── requirements.txt
└── README.md
```

## AWS Configuration

### 1. Amazon ECR

Created an Amazon ECR repository to store Docker images.

- Repository Name: `docker-pro-f`
- AWS Region: `us-east-2`

### 2. Amazon EC2

Created an Ubuntu EC2 instance to host the Docker container.

Configured:
- Docker installation
- AWS CLI
- SSH access
- Application port `5000`

### 3. GitHub Secrets

Configured the following secrets in GitHub repository settings:

| Secret | Purpose |
|---|---|
| `AWS_ACCESS_KEY_ID` | AWS access key |
| `AWS_SECRET_ACCESS_KEY` | AWS secret access key |
| `IPADDRESS` | EC2 public IP address |
| `KEY` | EC2 SSH private key |

Credentials are stored in GitHub Secrets instead of being hardcoded in the repository.

## Docker Configuration

The Flask application is containerized using Docker.

Port Mapping:

```bash
-p 5000:5000
```

The container runs the application and exposes it through the EC2 instance.

## Deployment Verification

Check running Docker containers on EC2:

```bash
docker ps
```

Check application logs:

```bash
docker logs ammar-app
```

Open the application in a browser:

```text
http://EC2_PUBLIC_IP:5000
```

Replace `EC2_PUBLIC_IP` with the public IPv4 address of your EC2 instance.

## Project Screenshots

### 1. Architecture Diagram

![Architecture Diagram](./screenshots/Architecture.png..png)

### 2. GitHub Actions - Successful Pipeline

![GitHub Actions Success](./screenshots/GitHub-Actions-Success.png)

### 3. Amazon ECR - Docker Image

![Amazon ECR Docker Image](./screenshots/ECR-Docker-Image.png)

### 4. AWS EC2 Instance Running

![EC2 Instance](./screenshots/EC2-Instance-Running.png)

### 5. Docker Container Running on EC2

![Docker Container](./screenshots/EC2-Docker-Container.png)

### 6. Live Application

![Live Application](./screenshots/Live-Application.png)

## Key Learnings

- Implemented an automated CI/CD pipeline using GitHub Actions.
- Built and managed Docker images.
- Created and configured Amazon ECR repositories.
- Deployed Docker containers on AWS EC2.
- Configured AWS credentials using GitHub Secrets.
- Automated remote deployment using SSH.
- Worked with Ubuntu Linux and AWS CLI.
- Understood an end-to-end cloud deployment workflow.

## Project Outcome

Successfully implemented an automated Docker CI/CD pipeline that builds a Docker image, pushes it to Amazon ECR, and deploys the updated application to an AWS EC2 instance whenever code is pushed to the `main` branch.

This project demonstrates practical knowledge of AWS, Docker, Linux, GitHub Actions, and CI/CD automation.

## Author

**Mohammed Ammar Iqbal Ahmed**

GitHub: [Ammar-9028](https://github.com/Ammar-9028)

Project Repository: [AWS ECR EC2 Docker CI/CD](https://github.com/Ammar-9028/aws-ecr-ec2-docker-cicd)
