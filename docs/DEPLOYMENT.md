# ReadmeMagic Deployment Guide

This guide covers various deployment options for ReadmeMagic, from development to production environments.

## Table of Contents

- [Prerequisites](#prerequisites)
- [Environment Configuration](#environment-configuration)
- [Local Development](#local-development)
- [Docker Deployment](#docker-deployment)
- [Production Deployment](#production-deployment)
- [Cloud Platforms](#cloud-platforms)
- [Monitoring and Maintenance](#monitoring-and-maintenance)
- [Troubleshooting](#troubleshooting)

## Prerequisites

### System Requirements
- **CPU**: 2+ cores recommended
- **RAM**: 4GB minimum, 8GB recommended
- **Storage**: 10GB available space
- **Network**: Stable internet connection for AI features

### Software Requirements
- **Node.js**: v18.0.0 or higher
- **Python**: v3.8 or higher
- **Git**: Latest version
- **Docker**: v20.0+ (for containerized deployment)
- **Docker Compose**: v2.0+ (for multi-container setup)

## Environment Configuration

### Environment Variables

Create the following environment files:

#### Backend (.env)
```bash
# OpenAI Configuration
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_API_BASE=https://api.openai.com/v1

# Flask Configuration
FLASK_ENV=production
FLASK_DEBUG=False
SECRET_KEY=your_super_secret_key_here

# Database Configuration (if using database)
DATABASE_URL=sqlite:///readmemagic.db

# CORS Configuration
CORS_ORIGINS=https://yourdomain.com,https://www.yourdomain.com

# Rate Limiting
RATE_LIMIT_ENABLED=True
RATE_LIMIT_PER_MINUTE=100

# GitHub Integration
GITHUB_CLIENT_ID=your_github_client_id
GITHUB_CLIENT_SECRET=your_github_client_secret
```

#### Frontend (.env)
```bash
# API Configuration
VITE_API_BASE_URL=https://api.yourdomain.com
VITE_APP_NAME=ReadmeMagic
VITE_APP_VERSION=1.0.0

# Feature Flags
VITE_ENABLE_AI_FEATURES=true
VITE_ENABLE_GITHUB_INTEGRATION=true
VITE_ENABLE_ANALYTICS=true

# Analytics (optional)
VITE_GOOGLE_ANALYTICS_ID=GA_MEASUREMENT_ID
```

## Local Development

### Quick Start
```bash
# Clone the repository
git clone https://github.com/alqudimi-technology/readmemagic.git
cd readmemagic

# Setup backend
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your configuration

# Setup frontend
cd ../frontend
npm install
cp .env.example .env
# Edit .env with your configuration

# Start development servers
# Terminal 1 - Backend
cd backend && source venv/bin/activate && python src/main.py

# Terminal 2 - Frontend
cd frontend && npm run dev
```

### Development URLs
- **Frontend**: http://localhost:5173
- **Backend API**: http://localhost:5002
- **API Documentation**: http://localhost:5002/docs

## Docker Deployment

### Single Container (All-in-One)

#### Dockerfile
```dockerfile
# Multi-stage build
FROM node:18-alpine AS frontend-build

WORKDIR /app/frontend
COPY frontend/package*.json ./
RUN npm ci --only=production

COPY frontend/ ./
RUN npm run build

FROM python:3.11-slim AS backend

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
COPY backend/requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# Copy backend code
COPY backend/ ./

# Copy built frontend
COPY --from=frontend-build /app/frontend/dist ./src/static

# Create non-root user
RUN useradd --create-home --shell /bin/bash app
USER app

EXPOSE 5000

CMD ["python", "src/main.py"]
```

#### Build and Run
```bash
# Build the image
docker build -t readmemagic:latest .

# Run the container
docker run -d \
  --name readmemagic \
  -p 5000:5000 \
  -e OPENAI_API_KEY=your_api_key \
  -e SECRET_KEY=your_secret_key \
  readmemagic:latest
```

### Multi-Container Setup

#### docker-compose.yml
```yaml
version: '3.8'

services:
  frontend:
    build:
      context: ./frontend
      dockerfile: Dockerfile
    ports:
      - "3000:80"
    environment:
      - VITE_API_BASE_URL=http://backend:5000
    depends_on:
      - backend
    networks:
      - readmemagic-network

  backend:
    build:
      context: ./backend
      dockerfile: Dockerfile
    ports:
      - "5000:5000"
    environment:
      - OPENAI_API_KEY=${OPENAI_API_KEY}
      - SECRET_KEY=${SECRET_KEY}
      - FLASK_ENV=production
      - DATABASE_URL=postgresql://user:password@db:5432/readmemagic
    depends_on:
      - db
      - redis
    volumes:
      - ./backend/logs:/app/logs
    networks:
      - readmemagic-network

  db:
    image: postgres:15-alpine
    environment:
      - POSTGRES_DB=readmemagic
      - POSTGRES_USER=user
      - POSTGRES_PASSWORD=password
    volumes:
      - postgres_data:/var/lib/postgresql/data
    networks:
      - readmemagic-network

  redis:
    image: redis:7-alpine
    volumes:
      - redis_data:/data
    networks:
      - readmemagic-network

  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf
      - ./ssl:/etc/nginx/ssl
    depends_on:
      - frontend
      - backend
    networks:
      - readmemagic-network

volumes:
  postgres_data:
  redis_data:

networks:
  readmemagic-network:
    driver: bridge
```

#### Deploy with Docker Compose
```bash
# Create environment file
cp .env.example .env
# Edit .env with your configuration

# Build and start services
docker-compose up -d --build

# View logs
docker-compose logs -f

# Scale backend service
docker-compose up -d --scale backend=3
```

## Production Deployment

### Server Setup

#### Ubuntu/Debian Server
```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install dependencies
sudo apt install -y python3 python3-pip python3-venv nodejs npm nginx certbot python3-certbot-nginx

# Create application user
sudo useradd --create-home --shell /bin/bash readmemagic
sudo usermod -aG sudo readmemagic

# Switch to application user
sudo su - readmemagic
```

#### Application Deployment
```bash
# Clone repository
git clone https://github.com/alqudimi-technology/readmemagic.git
cd readmemagic

# Setup backend
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pip install gunicorn

# Setup frontend
cd ../frontend
npm install
npm run build

# Copy built files to backend static directory
cp -r dist/* ../backend/src/static/
```

### Process Management with Systemd

#### Backend Service
```bash
# Create service file
sudo nano /etc/systemd/system/readmemagic-backend.service
```

```ini
[Unit]
Description=ReadmeMagic Backend
After=network.target

[Service]
Type=exec
User=readmemagic
Group=readmemagic
WorkingDirectory=/home/readmemagic/readmemagic/backend
Environment=PATH=/home/readmemagic/readmemagic/backend/venv/bin
EnvironmentFile=/home/readmemagic/readmemagic/backend/.env
ExecStart=/home/readmemagic/readmemagic/backend/venv/bin/gunicorn --bind 0.0.0.0:5000 --workers 4 src.main:app
Restart=always
RestartSec=3

[Install]
WantedBy=multi-user.target
```

#### Enable and Start Service
```bash
# Reload systemd and start service
sudo systemctl daemon-reload
sudo systemctl enable readmemagic-backend
sudo systemctl start readmemagic-backend

# Check status
sudo systemctl status readmemagic-backend
```

### Nginx Configuration

#### nginx.conf
```nginx
upstream backend {
    server 127.0.0.1:5000;
}

server {
    listen 80;
    server_name yourdomain.com www.yourdomain.com;
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name yourdomain.com www.yourdomain.com;

    ssl_certificate /etc/letsencrypt/live/yourdomain.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/yourdomain.com/privkey.pem;

    # Security headers
    add_header X-Frame-Options "SAMEORIGIN" always;
    add_header X-XSS-Protection "1; mode=block" always;
    add_header X-Content-Type-Options "nosniff" always;
    add_header Referrer-Policy "no-referrer-when-downgrade" always;
    add_header Content-Security-Policy "default-src 'self' http: https: data: blob: 'unsafe-inline'" always;

    # Gzip compression
    gzip on;
    gzip_vary on;
    gzip_min_length 1024;
    gzip_types text/plain text/css text/xml text/javascript application/javascript application/xml+rss application/json;

    # Static files
    location / {
        try_files $uri $uri/ @backend;
        expires 1y;
        add_header Cache-Control "public, immutable";
    }

    # API routes
    location /api {
        proxy_pass http://backend;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    # Fallback to backend
    location @backend {
        proxy_pass http://backend;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

#### SSL Certificate
```bash
# Obtain SSL certificate
sudo certbot --nginx -d yourdomain.com -d www.yourdomain.com

# Test automatic renewal
sudo certbot renew --dry-run
```

## Cloud Platforms

### AWS Deployment

#### Using AWS Elastic Beanstalk
```bash
# Install EB CLI
pip install awsebcli

# Initialize EB application
eb init readmemagic --region us-east-1

# Create environment
eb create production

# Deploy
eb deploy
```

#### Using AWS ECS with Fargate
```yaml
# docker-compose.aws.yml
version: '3.8'
services:
  backend:
    image: your-account.dkr.ecr.region.amazonaws.com/readmemagic:latest
    ports:
      - "5000:5000"
    environment:
      - OPENAI_API_KEY=${OPENAI_API_KEY}
    logging:
      driver: awslogs
      options:
        awslogs-group: /ecs/readmemagic
        awslogs-region: us-east-1
        awslogs-stream-prefix: ecs
```

### Google Cloud Platform

#### Using Cloud Run
```bash
# Build and push to Container Registry
gcloud builds submit --tag gcr.io/PROJECT_ID/readmemagic

# Deploy to Cloud Run
gcloud run deploy readmemagic \
  --image gcr.io/PROJECT_ID/readmemagic \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated \
  --set-env-vars OPENAI_API_KEY=your_key
```

### Heroku Deployment

#### heroku.yml
```yaml
build:
  docker:
    web: Dockerfile
run:
  web: python src/main.py
```

#### Deploy to Heroku
```bash
# Login to Heroku
heroku login

# Create app
heroku create readmemagic-app

# Set environment variables
heroku config:set OPENAI_API_KEY=your_key

# Deploy
git push heroku main
```

### DigitalOcean App Platform

#### app.yaml
```yaml
name: readmemagic
services:
- name: backend
  source_dir: /
  github:
    repo: your-username/readmemagic
    branch: main
  run_command: python src/main.py
  environment_slug: python
  instance_count: 1
  instance_size_slug: basic-xxs
  envs:
  - key: OPENAI_API_KEY
    value: your_key
    type: SECRET
  http_port: 5000
```

## Monitoring and Maintenance

### Health Checks

#### Backend Health Endpoint
```python
@app.route('/health')
def health_check():
    return {
        'status': 'healthy',
        'timestamp': datetime.utcnow().isoformat(),
        'version': '1.0.0'
    }
```

#### Monitoring Script
```bash
#!/bin/bash
# health-check.sh

URL="https://yourdomain.com/health"
RESPONSE=$(curl -s -o /dev/null -w "%{http_code}" $URL)

if [ $RESPONSE -eq 200 ]; then
    echo "Service is healthy"
    exit 0
else
    echo "Service is unhealthy (HTTP $RESPONSE)"
    # Restart service
    sudo systemctl restart readmemagic-backend
    exit 1
fi
```

### Logging Configuration

#### Python Logging
```python
import logging
from logging.handlers import RotatingFileHandler

if not app.debug:
    file_handler = RotatingFileHandler('logs/readmemagic.log', maxBytes=10240, backupCount=10)
    file_handler.setFormatter(logging.Formatter(
        '%(asctime)s %(levelname)s: %(message)s [in %(pathname)s:%(lineno)d]'
    ))
    file_handler.setLevel(logging.INFO)
    app.logger.addHandler(file_handler)
    app.logger.setLevel(logging.INFO)
```

### Backup Strategy

#### Database Backup
```bash
#!/bin/bash
# backup.sh

DATE=$(date +%Y%m%d_%H%M%S)
BACKUP_DIR="/home/readmemagic/backups"

# Create backup directory
mkdir -p $BACKUP_DIR

# Backup database
pg_dump readmemagic > $BACKUP_DIR/db_backup_$DATE.sql

# Backup application files
tar -czf $BACKUP_DIR/app_backup_$DATE.tar.gz /home/readmemagic/readmemagic

# Remove old backups (keep last 7 days)
find $BACKUP_DIR -name "*.sql" -mtime +7 -delete
find $BACKUP_DIR -name "*.tar.gz" -mtime +7 -delete
```

#### Automated Backup with Cron
```bash
# Add to crontab
crontab -e

# Backup daily at 2 AM
0 2 * * * /home/readmemagic/scripts/backup.sh
```

## Troubleshooting

### Common Issues

#### Port Already in Use
```bash
# Find process using port
sudo lsof -i :5000

# Kill process
sudo kill -9 PID
```

#### Permission Denied
```bash
# Fix file permissions
sudo chown -R readmemagic:readmemagic /home/readmemagic/readmemagic
sudo chmod -R 755 /home/readmemagic/readmemagic
```

#### SSL Certificate Issues
```bash
# Renew certificate
sudo certbot renew

# Test certificate
sudo certbot certificates
```

### Performance Optimization

#### Backend Optimization
```python
# Use connection pooling
from flask_sqlalchemy import SQLAlchemy

app.config['SQLALCHEMY_ENGINE_OPTIONS'] = {
    'pool_size': 10,
    'pool_recycle': -1,
    'pool_pre_ping': True
}
```

#### Frontend Optimization
```bash
# Build with optimization
npm run build

# Analyze bundle size
npm install -g webpack-bundle-analyzer
npx webpack-bundle-analyzer dist/static/js/*.js
```

### Scaling Considerations

#### Horizontal Scaling
- Use load balancer (Nginx, HAProxy, or cloud load balancer)
- Deploy multiple backend instances
- Use Redis for session storage
- Implement database read replicas

#### Vertical Scaling
- Increase server resources (CPU, RAM)
- Optimize database queries
- Implement caching strategies
- Use CDN for static assets

## Security Checklist

- [ ] Use HTTPS in production
- [ ] Set secure environment variables
- [ ] Implement rate limiting
- [ ] Use strong secret keys
- [ ] Keep dependencies updated
- [ ] Implement proper CORS policies
- [ ] Use security headers
- [ ] Regular security audits
- [ ] Backup encryption
- [ ] Access logging

---

For deployment support, contact: deployment-support@alqudimi.tech

