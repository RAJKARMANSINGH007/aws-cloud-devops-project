#!/bin/bash
set -e
APP_DIR="$HOME/aws-cloud-devops-project"
cd "$APP_DIR"
git pull origin main
docker build -t cloud-monitor .
docker rm -f cloud-monitor 2>/dev/null || true
docker run -d --restart unless-stopped --name cloud-monitor -p 80:5000 cloud-monitor
echo "Deployment complete"
