# ReadmeMagic - Quick Installation Guide

## Overview
ReadmeMagic is an AI-powered README generator that helps developers create professional README.md files for their projects.

## System Requirements
- **Node.js**: v18.0.0 or higher
- **Python**: v3.8 or higher
- **Git**: Latest version
- **OpenAI API Key**: For AI features (optional)

## Quick Start

### 1. Extract the Project
```bash
tar -xzf ReadmeMagic-Production-v1.0.0.tar.gz
cd ReadmeMagic
```

### 2. Backend Setup
```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env file with your OpenAI API key and other settings
```

### 3. Frontend Setup
```bash
cd ../frontend

# Install dependencies
npm install

# Configure environment
cp .env.example .env
# Edit .env file if needed
```

### 4. Start the Application

#### Development Mode
```bash
# Terminal 1 - Backend
cd backend
source venv/bin/activate
python src/main.py

# Terminal 2 - Frontend
cd frontend
npm run dev
```

#### Production Mode (Recommended)
```bash
# Build frontend
cd frontend
npm run build

# Copy built files to backend
cp -r dist/* ../backend/src/static/

# Start backend only
cd ../backend
source venv/bin/activate
python src/main.py
```

### 5. Access the Application
- **Development**: http://localhost:5173 (frontend) + http://localhost:5002 (backend)
- **Production**: http://localhost:5002 (all-in-one)

## Docker Installation (Alternative)

### Using Docker Compose
```bash
# Create environment file
cp .env.example .env
# Edit .env with your configuration

# Build and start
docker-compose up -d --build

# Access at http://localhost:5000
```

### Using Docker
```bash
# Build image
docker build -t readmemagic:latest .

# Run container
docker run -d \
  --name readmemagic \
  -p 5000:5000 \
  -e OPENAI_API_KEY=your_api_key \
  -e SECRET_KEY=your_secret_key \
  readmemagic:latest
```

## Configuration

### Environment Variables

#### Backend (.env)
```bash
# Required
OPENAI_API_KEY=your_openai_api_key_here
SECRET_KEY=your_super_secret_key_here

# Optional
FLASK_ENV=production
FLASK_DEBUG=False
CORS_ORIGINS=https://yourdomain.com
```

#### Frontend (.env)
```bash
# API Configuration
VITE_API_BASE_URL=http://localhost:5002

# Feature Flags
VITE_ENABLE_AI_FEATURES=true
VITE_ENABLE_GITHUB_INTEGRATION=true
```

## Features
- ✅ AI-powered content generation
- ✅ Multiple README templates
- ✅ GitHub integration
- ✅ Real-time preview
- ✅ Responsive design
- ✅ Offline support

## Troubleshooting

### Common Issues

#### Port Already in Use
```bash
# Find and kill process using port 5002
sudo lsof -i :5002
sudo kill -9 <PID>
```

#### Permission Errors
```bash
# Fix permissions
chmod +x backend/src/main.py
```

#### Missing Dependencies
```bash
# Reinstall backend dependencies
cd backend
pip install -r requirements.txt

# Reinstall frontend dependencies
cd frontend
npm install
```


---

**© 2024 Alqudimi Technology. All rights reserved.**

