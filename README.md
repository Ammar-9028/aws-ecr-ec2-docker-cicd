# AWS Docker CI/CD Pipeline using GitHub Actions, Amazon ECR & EC2

## Project Overview

This project demonstrates an automated CI/CD pipeline that builds a Docker image, pushes it to Amazon Elastic Container Registry (ECR), and deploys the application to an Ubuntu EC2 instance using GitHub Actions and SSH.

Whenever code is pushed to the `main` branch, GitHub Actions automatically builds and deploys the latest application version.

## Architecture

```text
Developer
   |
   v
GitHub Repository
   |
   v
GitHub Actions
   |
   v
Docker Image Build
   |
   v
Amazon ECR
   |
   v
SSH Connection
   |
   v
Ubuntu EC2 Instance
   |
   v
Docker Pull & Run
   |
   v
Flask Web Application
   |
   v
Port 5000
```
![AWS Docker CI/CD Architecture](screenshots/Architecture.png)

## Technologies Used

- AWS EC2 (Ubuntu)
- Amazon ECR
- AWS IAM
- Docker
- GitHub Actions
- Git
- Python
- Flask
- SSH

## CI/CD Workflow

1. Developer pushes code to the GitHub `main` branch.
2. GitHub Actions automatically triggers the workflow.
3. GitHub Actions checks out the source code.
4. AWS credentials are configured using GitHub Secrets.
5. GitHub Actions authenticates with Amazon ECR.
6. Docker builds the application image.
7. The image is tagged using the Git commit SHA.
8. The Docker image is pushed to Amazon ECR.
9. GitHub Actions connects to the EC2 instance using SSH.
10. EC2 authenticates with ECR and pulls the latest image.
11. The previous application container is removed.
12. A new Docker container is started.

## Docker Image Details

ECR Repository: `docker-pro-f`

AWS Region: `us-east-2`

Container Name: `ammar-app`

Application Port: `5000`

## Project Structure

```text
aws-ecr-ec2-docker-cicd/
│
├── .github/
│   └── workflows/
│       └── deploy.yml
│
├── app.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── .gitignore
└── README.md
```

## Run Locally

Build Docker image:

```bash
docker build -t docker-pro-f .
```

Run the container:

```bash
docker run -d -p 5000:5000 --name ammar-app docker-pro-f
```

Open the application:

`http://localhost:5000`

Stop and remove the container:

```bash
docker rm -f ammar-app
```

## AWS Configuration

### Amazon ECR

- Created a private ECR repository.
- Repository name: `docker-pro-f`.
- Used ECR to store Docker images.

### Amazon EC2

- Used an Ubuntu EC2 instance.
- Installed and configured Docker.
- Configured AWS CLI.
- Configured EC2 permissions to pull images from ECR.
- Deployed the application inside a Docker container.

### GitHub Secrets

Configured the following repository secrets:

- `AWS_ACCESS_KEY_ID`
- `AWS_SECRET_ACCESS_KEY`
- `IPADDRESS`
- `KEY`

These are used by GitHub Actions to authenticate with AWS and connect to EC2.

**Security:** Never store actual credentials or private SSH keys in the repository. Use restricted IAM permissions and rotate exposed credentials. OIDC can be implemented as a future security improvement.

## Deployment Verification

After successful deployment:

- Verified successful GitHub Actions workflow execution.
- Verified Docker image was pushed to Amazon ECR.
- Verified EC2 successfully pulled the image.
- Verified the Docker container was running.
- Opened the application through the EC2 public IP and port `5000`.

## Key Learnings

- Building Docker images.
- Pushing and pulling images from Amazon ECR.
- Automating deployments using GitHub Actions.
- Connecting to EC2 using SSH.
- Managing Docker containers.
- Working with AWS IAM and GitHub Secrets.
- Troubleshooting CI/CD deployment failures.

## Author

**Mohammed Ammar Iqbal Ahmed**

GitHub: https://github.com/Ammar-9028

