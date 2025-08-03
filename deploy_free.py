#!/usr/bin/env python3
"""
Free Deployment Script for AI Interviewer
Automates the setup process for deploying the application for free
"""

import os
import sys
import subprocess
import json
from pathlib import Path

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        sys.exit(1)
    print(f"✅ Python {sys.version_info.major}.{sys.version_info.minor} detected")

def install_dependencies():
    """Install required dependencies"""
    print("📦 Installing dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed successfully")
    except subprocess.CalledProcessError:
        print("❌ Failed to install dependencies")
        sys.exit(1)

def create_streamlit_config():
    """Create Streamlit configuration for deployment"""
    print("⚙️ Creating Streamlit configuration...")
    
    # Create .streamlit directory
    streamlit_dir = Path(".streamlit")
    streamlit_dir.mkdir(exist_ok=True)
    
    # Create config.toml
    config_content = """[server]
headless = true
enableCORS = false
enableXsrfProtection = false

[browser]
gatherUsageStats = false

[theme]
primaryColor = "#2E9BF5"
backgroundColor = "#FFFFFF"
secondaryBackgroundColor = "#F0F2F6"
textColor = "#262730"
"""
    
    with open(streamlit_dir / "config.toml", "w") as f:
        f.write(config_content)
    
    print("✅ Streamlit configuration created")

def create_secrets_template():
    """Create secrets template file"""
    print("🔐 Creating secrets template...")
    
    secrets_content = """# OpenAI Configuration
# Add your OpenAI API keys here (you can use multiple keys for rotation)
OPENAI_API_KEY = "your-openai-api-key-here"
OPENAI_API_KEY_1 = "your-second-openai-api-key-here"
OPENAI_API_KEY_2 = "your-third-openai-api-key-here"
OPENAI_API_KEY_3 = "your-fourth-openai-api-key-here"
OPENAI_API_KEY_4 = "your-fifth-openai-api-key-here"

# Optional: AWS Polly for text-to-speech (remove if not using)
aws_access_key_id = "your-aws-access-key"
aws_secret_access_key = "your-aws-secret-key"
"""
    
    with open(".streamlit/secrets.toml", "w") as f:
        f.write(secrets_content)
    
    print("✅ Secrets template created")
    print("⚠️  Remember to update .streamlit/secrets.toml with your actual API keys")

def create_procfile():
    """Create Procfile for Heroku deployment"""
    print("🚀 Creating Procfile for Heroku...")
    
    procfile_content = """web: streamlit run Homepage.py --server.port=$PORT --server.address=0.0.0.0
"""
    
    with open("Procfile", "w") as f:
        f.write(procfile_content)
    
    print("✅ Procfile created")

def create_runtime_txt():
    """Create runtime.txt for Heroku"""
    print("🐍 Creating runtime.txt...")
    
    runtime_content = """python-3.9.18
"""
    
    with open("runtime.txt", "w") as f:
        f.write(runtime_content)
    
    print("✅ runtime.txt created")

def create_railway_json():
    """Create railway.json for Railway deployment"""
    print("🚂 Creating Railway configuration...")
    
    railway_config = {
        "$schema": "https://railway.app/railway.schema.json",
        "build": {
            "builder": "NIXPACKS"
        },
        "deploy": {
            "startCommand": "streamlit run Homepage.py --server.port=$PORT --server.address=0.0.0.0",
            "healthcheckPath": "/",
            "healthcheckTimeout": 100,
            "restartPolicyType": "ON_FAILURE",
            "restartPolicyMaxRetries": 10
        }
    }
    
    with open("railway.json", "w") as f:
        json.dump(railway_config, f, indent=2)
    
    print("✅ Railway configuration created")

def create_dockerfile():
    """Create Dockerfile for containerized deployment"""
    print("🐳 Creating Dockerfile...")
    
    dockerfile_content = """FROM python:3.9-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \\
    gcc \\
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Expose port
EXPOSE 8501

# Set environment variables
ENV STREAMLIT_SERVER_PORT=8501
ENV STREAMLIT_SERVER_ADDRESS=0.0.0.0

# Run the application
CMD ["streamlit", "run", "Homepage.py", "--server.port=8501", "--server.address=0.0.0.0"]
"""
    
    with open("Dockerfile", "w") as f:
        f.write(dockerfile_content)
    
    print("✅ Dockerfile created")

def create_docker_compose():
    """Create docker-compose.yml for local development"""
    print("🐳 Creating docker-compose.yml...")
    
    compose_content = """version: '3.8'

services:
  ai-interviewer:
    build: .
    ports:
      - "8501:8501"
    environment:
      - OPENAI_API_KEY=${OPENAI_API_KEY}
    volumes:
      - .:/app
    restart: unless-stopped
"""
    
    with open("docker-compose.yml", "w") as f:
        f.write(compose_content)
    
    print("✅ docker-compose.yml created")

def create_github_actions():
    """Create GitHub Actions workflow for automated deployment"""
    print("🔄 Creating GitHub Actions workflow...")
    
    # Create .github/workflows directory
    workflows_dir = Path(".github/workflows")
    workflows_dir.mkdir(parents=True, exist_ok=True)
    
    workflow_content = """name: Deploy to Streamlit Cloud

on:
  push:
    branches: [ main, master ]
  pull_request:
    branches: [ main, master ]

jobs:
  deploy:
    runs-on: ubuntu-latest
    
    steps:
    - uses: actions/checkout@v3
    
    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: '3.9'
    
    - name: Install dependencies
      run: |
        python -m pip install --upgrade pip
        pip install -r requirements.txt
    
    - name: Run tests
      run: |
        python -c "import streamlit; print('Streamlit version:', streamlit.__version__)"
    
    - name: Deploy to Streamlit Cloud
      run: |
        echo "Deployment will be handled by Streamlit Cloud"
        echo "Make sure to connect your repository to Streamlit Cloud"
"""
    
    with open(workflows_dir / "deploy.yml", "w") as f:
        f.write(workflow_content)
    
    print("✅ GitHub Actions workflow created")

def create_readme_deployment():
    """Create deployment-specific README"""
    print("📖 Creating deployment README...")
    
    readme_content = """# AI Interviewer - Free Deployment

## 🚀 Quick Deploy Options

### Option 1: Streamlit Cloud (Recommended - Free)
1. Fork this repository to your GitHub account
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your GitHub repository
4. Set the main file path to: `Homepage.py`
5. Add your OpenAI API key in the secrets section
6. Deploy!

### Option 2: Railway (Free Tier)
1. Connect your GitHub repository to Railway
2. Railway will automatically detect the configuration
3. Add your environment variables in Railway dashboard
4. Deploy!

### Option 3: Heroku (Free Tier - Limited)
1. Install Heroku CLI
2. Run: `heroku create your-app-name`
3. Add your environment variables: `heroku config:set OPENAI_API_KEY=your-key`
4. Deploy: `git push heroku main`

### Option 4: Local Development
```bash
# Install dependencies
pip install -r requirements.txt

# Set environment variable
export OPENAI_API_KEY="your-api-key"

# Run the application
streamlit run Homepage.py
```

### Option 5: Docker
```bash
# Build and run with Docker
docker-compose up --build

# Or build manually
docker build -t ai-interviewer .
docker run -p 8501:8501 -e OPENAI_API_KEY=your-key ai-interviewer
```

## 🔧 Environment Variables

Required:
- `OPENAI_API_KEY`: Your OpenAI API key

Optional (for cost optimization):
- `OPENAI_API_KEY_1` through `OPENAI_API_KEY_4`: Additional API keys for rotation

## 💰 Cost Optimization

This deployment includes:
- API key rotation to maximize free tier usage
- Usage limits to prevent abuse
- Question caching to reduce API calls
- Local question banks for common scenarios

## 📊 Monitoring

The application includes built-in usage tracking and analytics to help you monitor costs and usage patterns.

## 🆘 Support

If you encounter any issues:
1. Check the logs in your deployment platform
2. Verify your API keys are correctly set
3. Ensure all dependencies are installed
4. Check the main README.md for detailed documentation
"""
    
    with open("DEPLOYMENT.md", "w") as f:
        f.write(readme_content)
    
    print("✅ Deployment README created")

def main():
    """Main deployment setup function"""
    print("🚀 AI Interviewer - Free Deployment Setup")
    print("=" * 50)
    
    # Check Python version
    check_python_version()
    
    # Install dependencies
    install_dependencies()
    
    # Create configuration files
    create_streamlit_config()
    create_secrets_template()
    create_procfile()
    create_runtime_txt()
    create_railway_json()
    create_dockerfile()
    create_docker_compose()
    create_github_actions()
    create_readme_deployment()
    
    print("\n" + "=" * 50)
    print("✅ Setup completed successfully!")
    print("\n📋 Next steps:")
    print("1. Update .streamlit/secrets.toml with your OpenAI API keys")
    print("2. Choose your deployment platform:")
    print("   - Streamlit Cloud (recommended): share.streamlit.io")
    print("   - Railway: railway.app")
    print("   - Heroku: heroku.com")
    print("   - Local: streamlit run Homepage.py")
    print("3. Deploy and start conducting interviews!")
    print("\n📖 See DEPLOYMENT.md for detailed instructions")
    print("💰 See streamlit_deployment_guide.md for cost optimization tips")

if __name__ == "__main__":
    main()