# AWS Docker CI/CD Pipeline using GitHub Actions, Amazon ECR & EC2

An end-to-end DevOps project that builds a Docker image from a GitHub repository, pushes it to Amazon Elastic Container Registry (ECR), and deploys it to an Ubuntu EC2 instance using AWS Systems Manager (SSM).

## Architecture

```text
Developer pushes code
        |
        v
GitHub Repository
        |
        v
GitHub Actions Workflow
        |
        v
Build Docker Image
        |
        v
Amazon ECR (private image registry)
        |
        v
AWS Systems Manager Run Command
        |
        v
Ubuntu EC2 (Docker pulls image)
        |
        v
Docker Container :80 -> :5000
        |
        v
Flask Web Application
```

## Tech Stack

- AWS EC2 (Ubuntu)
- AWS IAM and GitHub OIDC
- Amazon ECR
- AWS Systems Manager (SSM)
- Docker
- GitHub Actions
- Python and Flask

## How the pipeline works

1. A developer pushes a change to the `main` branch.
2. GitHub Actions checks out the repository.
3. GitHub authenticates to AWS using OIDC (no long-lived AWS access keys stored in GitHub).
4. GitHub Actions builds the Docker image.
5. The image is tagged with the Git commit SHA and pushed to Amazon ECR.
6. GitHub Actions calls AWS Systems Manager to run deployment commands on EC2.
7. EC2 authenticates to ECR using its attached IAM instance role and pulls the new image.
8. The previous container is replaced and the new container is started.
9. The workflow checks the `/health` endpoint before reporting success.

## Repository structure

```text
.
├── .github/
│   └── workflows/
│       └── deploy.yml
├── app.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── .gitignore
└── README.md
```

## Run locally with Docker

```bash
docker build -t devops-demo-app .
docker run -d --name devops-demo-app -p 5000:5000 devops-demo-app
```

Open:

- Application: `http://localhost:5000`
- Health check: `http://localhost:5000/health`

Stop and remove the local container:

```bash
docker rm -f devops-demo-app
```

## AWS setup prerequisites

Create these AWS resources before enabling the workflow:

### 1. ECR repository

Create a private ECR repository. Set its exact name in the GitHub repository variable `ECR_REPOSITORY`.

### 2. EC2 instance

Launch an Ubuntu EC2 instance and install Docker. Attach an EC2 instance profile with:
- ECR read access (for example, `AmazonEC2ContainerRegistryReadOnly`)
- SSM managed-instance permissions (for example, `AmazonSSMManagedInstanceCore`)

Ensure the SSM Agent is installed and the instance is online in Systems Manager.

Allow inbound TCP port 80 from the audiences that should access the demo. Do not expose SSH to the whole internet; restrict it to a trusted IP if SSH is required for administration.

The Ubuntu user running SSM commands must be able to run Docker without an interactive sudo prompt. Configure Docker permissions carefully and verify the SSM command execution user on your AMI.

### 3. GitHub OIDC IAM role

Configure an AWS IAM identity provider for `token.actions.githubusercontent.com` and create a role trusted by your GitHub repository. Restrict the trust policy to this repository and the `main` branch.

The GitHub Actions role needs permissions to:
- Authenticate to ECR and push images to the selected repository.
- Send SSM commands to the selected EC2 instance.
- Read the SSM command invocation result.

Use least-privilege policies scoped to your ECR repository and EC2 instance where possible.

## GitHub repository variables

In GitHub, open **Settings → Secrets and variables → Actions → Variables** and add:

| Variable | Example / value |
|---|---|
| `AWS_REGION` | `us-east-2` |
| `ECR_REPOSITORY` | `devops-demo-app` |
| `EC2_INSTANCE_ID` | `i-xxxxxxxxxxxxxxxxx` |
| `AWS_ROLE_ARN` | `arn:aws:iam::123456789012:role/github-actions-ecr-ec2-deploy` |

Replace all example values with your own AWS resource details. Do not copy the example account ID or instance ID.

No AWS access key or secret access key is required in GitHub because this workflow uses OIDC.

## Deploy

1. Push this repository to GitHub.
2. Create the AWS resources and GitHub variables described above.
3. Push a commit to the `main` branch, or manually run the workflow from the GitHub Actions tab.
4. Check the workflow logs for successful ECR push, SSM deployment, and health check.

After deployment, open `http://EC2_PUBLIC_IP/` and `http://EC2_PUBLIC_IP/health`.

## Cleanup to avoid AWS charges

When finished testing:
- Stop or terminate the EC2 instance.
- Delete the ECR image and repository if no longer needed.
- Remove unused IAM roles and policies created only for this lab.
- Review other AWS resources created during testing.

## Security notes

- Never commit AWS access keys, secret keys, `.pem` files, or `.env` files.
- GitHub Actions uses OIDC rather than long-lived AWS credentials.
- EC2 uses an instance role to pull from ECR.
- Keep IAM permissions scoped to the resources used by this project.
- Restrict inbound network access and use HTTPS before exposing a real production application.

## Author

Add your name and GitHub profile here.
