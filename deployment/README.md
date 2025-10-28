# 📦 Deployment Files

This directory contains all necessary configuration files and scripts for deploying AI Auditor to Digital Ocean.

## 📁 Files Overview

### Configuration Files

- **`nginx-aiauditor.conf`** - Nginx web server configuration
  - Serves Angular frontend
  - Reverse proxy for Flask backend API
  - Handles file uploads
  - Security headers and SSL support

- **`aiauditor.service`** - Systemd service configuration
  - Manages Flask backend as a system service
  - Auto-restart on failure
  - Logging configuration
  - Production settings

### Documentation

- **`DEPLOYMENT_GUIDE.md`** - Complete step-by-step deployment guide
  - Full installation instructions
  - Database setup
  - SSL configuration
  - Troubleshooting guide

- **`QUICK_REFERENCE.md`** - Quick command reference
  - Common commands for daily operations
  - Deployment updates
  - Monitoring and logs
  - Database operations

### Scripts

Located in `../backend/`:
- **`setup_server.sh`** - Initial server setup script
- **`deploy.sh`** - Update deployment script

## 🚀 Quick Start

### 1. Initial Deployment

```bash
# On your Digital Ocean droplet
cd /var/www/aiauditor
chmod +x backend/setup_server.sh
./backend/setup_server.sh

# Follow the DEPLOYMENT_GUIDE.md for complete instructions
```

### 2. Copy Configuration Files

```bash
# Nginx
sudo cp deployment/nginx-aiauditor.conf /etc/nginx/sites-available/aiauditor
sudo ln -s /etc/nginx/sites-available/aiauditor /etc/nginx/sites-enabled/

# Systemd service
sudo cp deployment/aiauditor.service /etc/systemd/system/
sudo systemctl daemon-reload
```

### 3. Verify Setup

```bash
# Test Nginx config
sudo nginx -t

# Start services
sudo systemctl start aiauditor
sudo systemctl start nginx

# Check status
sudo systemctl status aiauditor
sudo systemctl status nginx
```

## 📚 Documentation Order

1. **Start here:** `DEPLOYMENT_GUIDE.md` - For first-time deployment
2. **Keep handy:** `QUICK_REFERENCE.md` - For daily operations
3. **Troubleshooting:** Check logs section in either guide

## 🔧 Customization

Before deploying, customize these files:

### nginx-aiauditor.conf
```nginx
# Line 9: Update with your domain or IP
server_name your-domain.com;
```

### aiauditor.service
```ini
# Lines are already configured, but verify paths match your setup
WorkingDirectory=/var/www/aiauditor/backend
```

### Frontend Environment
```typescript
// frontend/frontend-app/src/environments/environment.prod.ts
backendBaseUrl: 'http://YOUR_DROPLET_IP/api'
```

## 🔒 Security Notes

- Never commit `.env` files with real credentials
- Always use SSL in production (see deployment guide)
- Keep system packages updated
- Enable firewall (UFW)
- Use SSH keys, not passwords

## 📞 Support

If you encounter issues:

1. Check service logs: `sudo journalctl -u aiauditor -f`
2. Check Nginx logs: `sudo tail -f /var/log/nginx/aiauditor_error.log`
3. Verify database connection: `python3 backend/db_client_postgres.py`
4. Consult `DEPLOYMENT_GUIDE.md` troubleshooting section

## 📝 Notes

- All scripts assume Ubuntu 22.04 LTS
- PostgreSQL 15 is used for the database
- Python 3.11 is required for the backend
- Node.js 20 is required for building the frontend
- Minimum 2GB RAM recommended for the droplet
