# 🚀 AI Auditor - Digital Ocean Deployment Guide

Complete guide to deploy AI Auditor to Digital Ocean with PostgreSQL database.

## 📋 Prerequisites

- Digital Ocean Droplet (Ubuntu 22.04 LTS, 2GB RAM minimum)
- Digital Ocean Managed PostgreSQL 15 Database
- SSH access to your droplet
- Domain name (optional, for SSL)

## 🔐 Database Credentials

Your PostgreSQL database credentials (keep these secure, never commit to git):
- **Host:** postgres-aiaudit-do-user-27323449-0.i.db.ondigitalocean.com
- **Port:** 25060
- **Database:** defaultdb
- **Username:** doadmin
- **Password:** [Your password from Digital Ocean dashboard]
- **SSL Mode:** require

---

## 🎯 Step 1: Connect to Your Droplet via SSH

```bash
# Connect using SSH key
ssh root@YOUR_DROPLET_IP

# Or if you created a user account
ssh username@YOUR_DROPLET_IP
```

---

## 📦 Step 2: Run Initial Server Setup

```bash
# Clone your repository
cd /tmp
git clone https://github.com/arsagarlupo/AIAuditer.git
cd AIAuditer

# Make setup script executable
chmod +x backend/setup_server.sh

# Run setup script
./backend/setup_server.sh
```

This script will install:
- Python 3.11
- Node.js 20
- Nginx
- PostgreSQL client tools
- Create necessary directories

---

## 📥 Step 3: Clone Repository to Production Location

```bash
# Navigate to application directory
cd /var/www/aiauditor

# Clone your repository
git clone https://github.com/arsagarlupo/AIAuditer.git .

# Or if already cloned, copy files
# cp -r /tmp/AIAuditer/* .
```

---

## 🗄️ Step 4: Initialize Database

```bash
# Connect to your Digital Ocean PostgreSQL and create tables
psql -h postgres-aiaudit-do-user-27323449-0.i.db.ondigitalocean.com \
     -U doadmin \
     -d defaultdb \
     -p 25060 \
     -f /var/www/aiauditor/backend/schema.sql

# Enter password when prompted
```

**Expected output:** You should see success messages for table creation.

To verify tables were created:
```bash
psql -h postgres-aiaudit-do-user-27323449-0.i.db.ondigitalocean.com \
     -U doadmin \
     -d defaultdb \
     -p 25060 \
     -c "\dt"
```

---

## 🐍 Step 5: Setup Backend

```bash
cd /var/www/aiauditor/backend

# Create virtual environment
python3.11 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install --upgrade pip
pip install -r requirements.txt

# Test database connection
python3 db_client_postgres.py
# Should output: ✅ Database connection successful!

# Test Flask app
python3 app.py
# If successful, press Ctrl+C to stop

# Deactivate virtual environment
deactivate
```

---

## 🎨 Step 6: Build Frontend

```bash
cd /var/www/aiauditor/frontend/frontend-app

# Install dependencies
npm install

# Update environment with your droplet IP
# Edit: src/environments/environment.prod.ts
# Change: backendBaseUrl: 'http://YOUR_DROPLET_IP/api'
nano src/environments/environment.prod.ts

# Build for production
npm run build -- --configuration=production
```

The build output will be in: `dist/frontend-app/browser/`

---

## 🌐 Step 7: Configure Nginx

```bash
# Copy Nginx configuration
sudo cp /var/www/aiauditor/deployment/nginx-aiauditor.conf /etc/nginx/sites-available/aiauditor

# Edit configuration with your domain or IP
sudo nano /etc/nginx/sites-available/aiauditor
# Update: server_name YOUR_DROPLET_IP;

# Create symbolic link to enable site
sudo ln -s /etc/nginx/sites-available/aiauditor /etc/nginx/sites-enabled/

# Remove default Nginx site
sudo rm /etc/nginx/sites-enabled/default

# Test Nginx configuration
sudo nginx -t

# Reload Nginx
sudo systemctl reload nginx
```

---

## ⚙️ Step 8: Setup Backend Service

```bash
# Create log directory
sudo mkdir -p /var/log/aiauditor
sudo chown www-data:www-data /var/log/aiauditor

# Copy systemd service file
sudo cp /var/www/aiauditor/deployment/aiauditor.service /etc/systemd/system/

# Reload systemd
sudo systemctl daemon-reload

# Enable service to start on boot
sudo systemctl enable aiauditor

# Start the service
sudo systemctl start aiauditor

# Check status
sudo systemctl status aiauditor
```

**Expected output:** Service should be "active (running)"

---

## ✅ Step 9: Verify Deployment

### Test Backend API
```bash
# From your droplet
curl http://localhost:5000/

# Should return: {"message":"AI Auditor Backend - Digital Ocean PostgreSQL 🚀"}

# Test health endpoint
curl http://localhost:5000/api/health
```

### Test Frontend
```bash
# From your droplet
curl http://localhost/

# Should return HTML content
```

### Test from External
```bash
# From your local machine
curl http://YOUR_DROPLET_IP/
curl http://YOUR_DROPLET_IP/api/health
```

---

## 🔒 Step 10: Setup SSL (Optional but Recommended)

```bash
# Install Certbot
sudo apt install -y certbot python3-certbot-nginx

# Get SSL certificate (replace with your domain)
sudo certbot --nginx -d your-domain.com -d www.your-domain.com

# Certbot will automatically configure Nginx for HTTPS

# Test auto-renewal
sudo certbot renew --dry-run
```

---

## 🔄 Updating Your Application

For future updates, use the deploy script:

```bash
cd /var/www/aiauditor
chmod +x backend/deploy.sh
./backend/deploy.sh
```

Or manually:
```bash
# Pull latest code
git pull origin master

# Update backend
cd backend
source venv/bin/activate
pip install -r requirements.txt
deactivate

# Rebuild frontend
cd ../frontend/frontend-app
npm install
npm run build -- --configuration=production

# Restart services
sudo systemctl restart aiauditor
sudo systemctl reload nginx
```

---

## 📊 Monitoring & Logs

### View Backend Logs
```bash
# Real-time logs
sudo journalctl -u aiauditor -f

# Last 100 lines
sudo journalctl -u aiauditor -n 100

# Gunicorn logs
sudo tail -f /var/log/aiauditor/error.log
sudo tail -f /var/log/aiauditor/access.log
```

### View Nginx Logs
```bash
sudo tail -f /var/log/nginx/aiauditor_access.log
sudo tail -f /var/log/nginx/aiauditor_error.log
```

### Check Service Status
```bash
sudo systemctl status aiauditor
sudo systemctl status nginx
```

---

## 🔧 Troubleshooting

### Backend won't start
```bash
# Check logs
sudo journalctl -u aiauditor -n 50

# Test manually
cd /var/www/aiauditor/backend
source venv/bin/activate
python3 app.py
```

### Database connection fails
```bash
# Test connection
cd /var/www/aiauditor/backend
source venv/bin/activate
python3 db_client_postgres.py
```

### Frontend shows 502 Bad Gateway
- Backend service is not running
- Check: `sudo systemctl status aiauditor`
- Start: `sudo systemctl start aiauditor`

### Permission errors
```bash
# Fix upload directory permissions
sudo chown -R www-data:www-data /var/www/uploads
sudo chmod 755 /var/www/uploads

# Fix application permissions
sudo chown -R www-data:www-data /var/www/aiauditor
```

---

## 🔐 Security Checklist

- [ ] SSH key authentication enabled
- [ ] Password authentication disabled
- [ ] Firewall configured (UFW)
- [ ] SSL certificate installed
- [ ] Database uses SSL connection
- [ ] `.env` file has proper permissions (600)
- [ ] Regular backups enabled
- [ ] Keep system updated: `sudo apt update && sudo apt upgrade`

---

## 📞 Support

For issues, check:
1. Backend logs: `sudo journalctl -u aiauditor -f`
2. Nginx logs: `sudo tail -f /var/log/nginx/aiauditor_error.log`
3. Database connectivity: `python3 backend/db_client_postgres.py`

---

## 🎉 You're Done!

Your AI Auditor application is now deployed on Digital Ocean!

- **Frontend:** http://YOUR_DROPLET_IP
- **Backend API:** http://YOUR_DROPLET_IP/api
- **Health Check:** http://YOUR_DROPLET_IP/api/health

With SSL: https://your-domain.com
