# AWS Glue Jupyter Environment

Local development environment for testing Spark queries in AWS Glue with Docker.

## Prerequisites
- Docker and Docker Compose

## Setup

1. **Configure environment variables** in `.env`:
   - Create .env
   - Set env variables:
   ```env
   AWS_ACCESS_KEY_ID="your_key"
   AWS_SECRET_ACCESS_KEY="your_secret"
   AWS_REGION="eu-west-1"
   ROLE_ARN="arn:aws:iam::account:role/your-role"
   ```

2. **Start the environment:**
   ```bash
   chmod +x ./build-env.sh
   ./build-env.sh
   ```

3. **Access Jupyter Lab:** http://localhost:8888
