# AWS Cloud Infrastructure Deployment & Monitoring Project

A beginner-friendly Cloud/DevOps portfolio project: a live server monitoring dashboard built with Python/Flask, containerized with Docker, version-controlled with GitHub, and designed for deployment on an AWS EC2 Ubuntu virtual machine.

## What it demonstrates
- Linux virtual machine deployment on AWS EC2
- Security Groups and SSH/network access
- Docker containerization
- Git/GitHub and GitHub Actions CI
- Python scripting/application basics
- Infrastructure monitoring concepts
- Extension tasks: IAM role, S3 and CloudWatch alarm

## Run locally (Windows / VS Code)
1. Install Python 3.11+ and VS Code.
2. Open this folder in VS Code.
3. Open Terminal and run:
   `python -m venv .venv`
4. Activate it in PowerShell:
   `.\\.venv\\Scripts\\Activate.ps1`
5. Install dependencies:
   `pip install -r requirements.txt`
6. Start:
   `python app.py`
7. Open `http://127.0.0.1:5000`

## Run with Docker
`docker build -t cloud-monitor .`
`docker run --rm -p 5000:5000 cloud-monitor`
Then open `http://localhost:5000`.

## AWS deployment checklist
Create an Ubuntu EC2 instance, allow SSH (22) only from your IP and HTTP (80) publicly, install Git + Docker, clone this repository, and run `./deploy.sh`. Then open the EC2 public IPv4 address in a browser.

For a complete portfolio implementation, also attach an IAM role to EC2, create an S3 bucket for project artifacts/backups, enable CloudWatch detailed monitoring/agent as appropriate, and create a CPU alarm. Document screenshots in the README after completing those steps.

## Important
Do not claim IAM, S3, CloudWatch, migration, or automated CD on a resume until you have actually configured and tested those pieces in your own AWS account.
