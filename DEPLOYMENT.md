# 🚀 Deployment Guide - Credit Risk Assessment System

## 📋 Pre-Deployment Checklist

- [ ] All dependencies installed (`pip install -r requirements.txt`)
- [ ] Model trained successfully (`python train_model.py`)
- [ ] Application tested locally (`streamlit run app.py`)
- [ ] No errors in console
- [ ] All features working
- [ ] Security settings reviewed
- [ ] Documentation complete

---

## 🖥️ Local Deployment

### Option 1: Direct Run
```bash
cd "c:\Users\saina\Downloads\credit project updated"
streamlit run app.py
```

### Option 2: Using Launcher
```bash
python main.py
```

### Custom Port
```bash
streamlit run app.py --server.port 8502
```

### Custom Host (Network Access)
```bash
streamlit run app.py --server.address 0.0.0.0 --server.port 8501
```

---

## ☁️ Cloud Deployment Options

### 1. Streamlit Community Cloud (Recommended for Demo)

**Pros:** Free, Easy, Fast deployment  
**Cons:** Limited resources, Public by default

**Steps:**
1. Create GitHub repository
2. Push your code
3. Visit https://streamlit.io/cloud
4. Sign in with GitHub
5. Click "New app"
6. Select your repo
7. Choose main file: `app.py`
8. Click "Deploy"

**Configuration:**
Create `.streamlit/config.toml`:
```toml
[server]
maxUploadSize = 200

[theme]
primaryColor = "#3498db"
backgroundColor = "#ffffff"
secondaryBackgroundColor = "#f0f2f6"
textColor = "#262730"
font = "sans serif"
```

**Secrets Management:**
Add to Streamlit Cloud secrets (optional):
```toml
[passwords]
admin_password = "your_secure_password"
```

---

### 2. Heroku Deployment

**Pros:** Professional, Scalable, Custom domain  
**Cons:** Paid (after free tier)

**Files Needed:**

**Procfile:**
```
web: sh setup.sh && streamlit run app.py --server.port=$PORT --server.address=0.0.0.0
```

**setup.sh:**
```bash
mkdir -p ~/.streamlit/

echo "\
[server]\n\
headless = true\n\
port = $PORT\n\
enableCORS = false\n\
\n\
" > ~/.streamlit/config.toml
```

**runtime.txt:**
```
python-3.10.12
```

**Steps:**
```bash
# Install Heroku CLI
heroku login

# Create app
heroku create your-app-name

# Push to Heroku
git push heroku main

# Open app
heroku open
```

---

### 3. AWS EC2 Deployment

**Pros:** Full control, Scalable, Professional  
**Cons:** Requires AWS knowledge, More expensive

**Steps:**

1. **Launch EC2 Instance**
   - Amazon Linux 2 or Ubuntu
   - t2.medium or higher
   - Open port 8501 in security group

2. **Connect & Setup**
```bash
ssh -i your-key.pem ec2-user@your-instance-ip

# Update system
sudo yum update -y  # Amazon Linux
# or
sudo apt update && sudo apt upgrade -y  # Ubuntu

# Install Python
sudo yum install python3 python3-pip -y
# or
sudo apt install python3 python3-pip -y

# Clone repository
git clone your-repo-url
cd your-repo

# Install dependencies
pip3 install -r requirements.txt

# Train model
python3 train_model.py
```

3. **Run with systemd (Background Service)**

Create `/etc/systemd/system/creditrisk.service`:
```ini
[Unit]
Description=Credit Risk Assessment System
After=network.target

[Service]
Type=simple
User=ec2-user
WorkingDirectory=/home/ec2-user/credit-project
ExecStart=/usr/local/bin/streamlit run app.py --server.port 8501 --server.address 0.0.0.0
Restart=always

[Install]
WantedBy=multi-user.target
```

Enable and start:
```bash
sudo systemctl enable creditrisk
sudo systemctl start creditrisk
sudo systemctl status creditrisk
```

4. **Setup Nginx Reverse Proxy** (Optional)
```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://localhost:8501;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_set_header Host $host;
        proxy_cache_bypass $http_upgrade;
    }
}
```

---

### 4. Azure App Service

**Pros:** Microsoft ecosystem integration  
**Cons:** Can be expensive

**Steps:**
1. Create App Service (Python 3.10)
2. Configure deployment:
   - Use GitHub Actions or Azure DevOps
3. Set environment variables
4. Deploy from Git

**startup.txt:**
```bash
python -m streamlit run app.py --server.port 8000 --server.address 0.0.0.0
```

---

### 5. Google Cloud Platform (Cloud Run)

**Pros:** Serverless, Auto-scaling  
**Cons:** Cold starts

**Dockerfile:**
```dockerfile
FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8080

CMD streamlit run app.py --server.port 8080 --server.address 0.0.0.0
```

**Steps:**
```bash
# Build
docker build -t credit-risk-app .

# Tag for GCR
docker tag credit-risk-app gcr.io/your-project/credit-risk-app

# Push
docker push gcr.io/your-project/credit-risk-app

# Deploy to Cloud Run
gcloud run deploy credit-risk --image gcr.io/your-project/credit-risk-app --platform managed
```

---

### 6. Docker Deployment (Any Platform)

**Dockerfile:**
```dockerfile
FROM python:3.10-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY . .

# Create necessary directories
RUN mkdir -p database models

# Train model (if not included)
# RUN python train_model.py

EXPOSE 8501

HEALTHCHECK CMD curl --fail http://localhost:8501/_stcore/health || exit 1

CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

**docker-compose.yml:**
```yaml
version: '3.8'

services:
  credit-risk-app:
    build: .
    ports:
      - "8501:8501"
    volumes:
      - ./database:/app/database
      - ./models:/app/models
    environment:
      - PYTHONUNBUFFERED=1
    restart: unless-stopped
```

**Commands:**
```bash
# Build
docker build -t credit-risk-app .

# Run
docker run -p 8501:8501 credit-risk-app

# Or with docker-compose
docker-compose up -d
```

---

## 🗄️ Database Migration (For Production)

### Switch to PostgreSQL (Recommended)

**Why?** Better for production, concurrent users, larger datasets

**Installation:**
```bash
pip install psycopg2-binary
```

**database.py changes:**
```python
import psycopg2
from psycopg2 import pool

# Connection pool
connection_pool = psycopg2.pool.SimpleConnectionPool(
    1, 20,
    user="your_user",
    password="your_password",
    host="your_host",
    port="5432",
    database="credit_risk"
)

def get_connection():
    return connection_pool.getconn()
```

**Environment Variables:**
```bash
export DB_USER=your_user
export DB_PASSWORD=your_password
export DB_HOST=your_host
export DB_NAME=credit_risk
```

---

## 🔐 Security Hardening

### 1. Environment Variables
Create `.env` file (don't commit):
```bash
SECRET_KEY=your-secret-key-here
ADMIN_USERNAME=admin
ADMIN_PASSWORD=secure-password-123
DATABASE_URL=postgresql://user:pass@host/db
```

**Load in app.py:**
```python
from dotenv import load_dotenv
import os

load_dotenv()

ADMIN_USERNAME = os.getenv('ADMIN_USERNAME', 'admin')
ADMIN_PASSWORD = os.getenv('ADMIN_PASSWORD', 'admin123')
```

### 2. HTTPS Configuration
Use SSL certificate (Let's Encrypt):
```bash
sudo certbot --nginx -d your-domain.com
```

### 3. Rate Limiting
Add to nginx config:
```nginx
limit_req_zone $binary_remote_addr zone=login:10m rate=5r/m;

location /login {
    limit_req zone=login burst=3 nodelay;
    proxy_pass http://localhost:8501;
}
```

### 4. Firewall Rules
```bash
# Allow only necessary ports
sudo ufw allow 22/tcp  # SSH
sudo ufw allow 80/tcp  # HTTP
sudo ufw allow 443/tcp  # HTTPS
sudo ufw enable
```

---

## 📊 Monitoring & Logging

### Application Logs
```python
import logging

logging.basicConfig(
    filename='app.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

# In your code
logging.info(f"User {username} logged in")
logging.error(f"Prediction failed: {error}")
```

### System Monitoring

**Option 1: Built-in**
```bash
# Monitor logs
tail -f app.log

# Check system resources
htop
```

**Option 2: External Services**
- **Datadog** - Full monitoring suite
- **New Relic** - APM and monitoring
- **Sentry** - Error tracking
- **CloudWatch** (AWS) - AWS-specific

---

## 🧪 Testing Before Deployment

### 1. Load Testing
```bash
pip install locust

# Create locustfile.py
from locust import HttpUser, task, between

class CreditRiskUser(HttpUser):
    wait_time = between(1, 3)
    
    @task
    def view_home(self):
        self.client.get("/")
    
    @task
    def make_prediction(self):
        self.client.post("/predict", json={...})

# Run
locust -f locustfile.py --host=http://localhost:8501
```

### 2. Security Testing
```bash
# Check for vulnerabilities
pip install safety
safety check

# SQL injection testing
# Try entering SQL in forms: ' OR '1'='1
```

### 3. Performance Testing
```bash
# Profile your app
python -m cProfile -o profile.stats app.py

# Analyze
python -m pstats profile.stats
```

---

## 🔄 Backup Strategy

### 1. Database Backup
```bash
# SQLite
cp database/credit_risk.db backup/credit_risk_$(date +%Y%m%d).db

# PostgreSQL
pg_dump credit_risk > backup_$(date +%Y%m%d).sql
```

### 2. Automated Backups (Cron)
```bash
# Edit crontab
crontab -e

# Daily backup at 2 AM
0 2 * * * /path/to/backup_script.sh
```

**backup_script.sh:**
```bash
#!/bin/bash
DATE=$(date +%Y%m%d)
cp /app/database/credit_risk.db /backup/db_$DATE.db
find /backup -name "db_*.db" -mtime +7 -delete  # Keep 7 days
```

---

## 📈 Scaling Strategies

### Vertical Scaling
- Increase server resources (CPU, RAM)
- Move to higher-tier instance

### Horizontal Scaling
- Run multiple app instances
- Use load balancer
- Shared database
- Session persistence (Redis)

### Database Scaling
- Read replicas
- Connection pooling
- Query optimization
- Caching layer (Redis)

---

## ✅ Post-Deployment Checklist

- [ ] Application accessible via URL
- [ ] HTTPS working (if configured)
- [ ] All pages load correctly
- [ ] Login/registration working
- [ ] Predictions functioning
- [ ] Database operations successful
- [ ] Bulk upload working
- [ ] Admin panel accessible
- [ ] Logs being captured
- [ ] Backups configured
- [ ] Monitoring in place
- [ ] Performance acceptable
- [ ] Security hardened
- [ ] Documentation updated with URLs

---

## 🆘 Troubleshooting Deployment

### Port Already in Use
```bash
# Find process
lsof -i :8501  # Linux/Mac
netstat -ano | findstr :8501  # Windows

# Kill process
kill -9 PID  # Linux/Mac
taskkill /PID PID /F  # Windows
```

### Module Not Found
```bash
pip install -r requirements.txt --upgrade
```

### Permission Denied
```bash
chmod +x script.sh
sudo chown -R user:user /app
```

### Database Connection Failed
```bash
# Check database running
systemctl status postgresql

# Check credentials
psql -U username -d database_name -h hostname
```

### Out of Memory
```bash
# Check memory usage
free -m

# Increase swap (Linux)
sudo fallocate -l 2G /swapfile
sudo chmod 600 /swapfile
sudo mkswap /swapfile
sudo swapon /swapfile
```

---

## 📞 Support Resources

- **Streamlit Docs:** https://docs.streamlit.io
- **Deployment Gallery:** https://streamlit.io/gallery
- **Community Forum:** https://discuss.streamlit.io
- **GitHub Issues:** Create issues in your repo

---

## 💰 Cost Estimates

| Platform | Free Tier | Paid Plans | Best For |
|----------|-----------|------------|----------|
| Streamlit Cloud | ✅ (Limited) | ~$0-100/mo | Demo, Personal |
| Heroku | ✅ (550 hrs) | $7-50/mo | Small-Medium |
| AWS EC2 | ✅ (12 months) | $10-200/mo | Full Control |
| Azure | ✅ ($200 credit) | $13-100/mo | Enterprise |
| GCP Cloud Run | ✅ (Generous) | Pay-per-use | Auto-scale |
| Digital Ocean | ❌ | $5-40/mo | Simple, Cheap |

---

**Ready to Deploy? Start with Streamlit Cloud for testing, then move to AWS/Heroku for production!**

---

*Last Updated: October 5, 2026*  
*Deployment Status: Ready ✅*
