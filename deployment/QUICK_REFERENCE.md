# 🚀 AI Auditor - Quick Deployment Commands

## One-Time Setup Commands (Run on Fresh Droplet)

```bash
# 1. Connect to droplet
ssh root@YOUR_DROPLET_IP

# 2. Run server setup
git clone https://github.com/arsagarlupo/AIAuditer.git /var/www/aiauditor
cd /var/www/aiauditor
chmod +x backend/setup_server.sh
./backend/setup_server.sh

# 3. Initialize database
psql -h postgres-aiaudit-do-user-27323449-0.i.db.ondigitalocean.com \
     -U doadmin -d defaultdb -p 25060 \
     -f backend/schema.sql
# Password: AVNS_xN3rQSxDjcg1g3uxroo

# 4. Setup backend
cd backend
python3.11 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python3 db_client_postgres.py  # Test connection
deactivate

# 5. Build frontend
cd ../frontend/frontend-app
nano src/environments/environment.prod.ts  # Update with your IP
npm install
npm run build -- --configuration=production

# 6. Configure Nginx
sudo cp ../../deployment/nginx-aiauditor.conf /etc/nginx/sites-available/aiauditor
sudo nano /etc/nginx/sites-available/aiauditor  # Update server_name
sudo ln -s /etc/nginx/sites-available/aiauditor /etc/nginx/sites-enabled/
sudo rm /etc/nginx/sites-enabled/default
sudo nginx -t
sudo systemctl reload nginx

# 7. Setup service
sudo mkdir -p /var/log/aiauditor
sudo chown www-data:www-data /var/log/aiauditor
sudo cp ../../deployment/aiauditor.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable aiauditor
sudo systemctl start aiauditor

# 8. Verify
sudo systemctl status aiauditor
curl http://localhost:5000/api/health
curl http://YOUR_DROPLET_IP/
```

---

## Daily Operations

### View Logs
```bash
# Backend logs (real-time)
sudo journalctl -u aiauditor -f

# Nginx logs
sudo tail -f /var/log/nginx/aiauditor_error.log
```

### Restart Services
```bash
# Restart backend
sudo systemctl restart aiauditor

# Reload Nginx (without dropping connections)
sudo systemctl reload nginx

# Restart Nginx (drops connections)
sudo systemctl restart nginx
```

### Check Status
```bash
sudo systemctl status aiauditor
sudo systemctl status nginx
```

---

## Deployment Updates

```bash
# Quick deploy (using script)
cd /var/www/aiauditor
./backend/deploy.sh

# OR Manual deploy
git pull origin master
cd backend
source venv/bin/activate
pip install -r requirements.txt
deactivate
cd ../frontend/frontend-app
npm install
npm run build -- --configuration=production
sudo systemctl restart aiauditor
sudo systemctl reload nginx
```

---

## Database Operations

### Connect to Database
```bash
psql -h postgres-aiaudit-do-user-27323449-0.i.db.ondigitalocean.com \
     -U doadmin -d defaultdb -p 25060
# Password: AVNS_xN3rQSxDjcg1g3uxroo
```

### Common Queries
```sql
-- List all tables
\dt

-- Check websites count
SELECT COUNT(*) FROM websites;

-- View recent reports
SELECT id, website_id, created_at FROM reports ORDER BY created_at DESC LIMIT 10;

-- View alerts
SELECT * FROM alerts ORDER BY created_at DESC LIMIT 20;

-- Exit
\q
```

### Backup Database
```bash
pg_dump -h postgres-aiaudit-do-user-27323449-0.i.db.ondigitalocean.com \
        -U doadmin -d defaultdb -p 25060 \
        > backup_$(date +%Y%m%d).sql
```

---

## Troubleshooting

### Backend not responding
```bash
# Check if service is running
sudo systemctl status aiauditor

# Restart service
sudo systemctl restart aiauditor

# View recent errors
sudo journalctl -u aiauditor -n 50

# Test manually
cd /var/www/aiauditor/backend
source venv/bin/activate
python3 app.py
```

### Frontend shows 502 Bad Gateway
```bash
# Backend is not running
sudo systemctl start aiauditor

# Check if backend is listening on port 5000
sudo netstat -tulpn | grep 5000

# Check Nginx configuration
sudo nginx -t
```

### Database connection issues
```bash
# Test connection
cd /var/www/aiauditor/backend
source venv/bin/activate
python3 db_client_postgres.py

# Check .env file
cat .env | grep POSTGRES
```

### File upload issues
```bash
# Fix permissions
sudo chown -R www-data:www-data /var/www/uploads
sudo chmod 755 /var/www/uploads

# Check disk space
df -h

# Check upload directory
ls -la /var/www/uploads
```

---

## SSL Setup (Certbot)

```bash
# Install Certbot
sudo apt install -y certbot python3-certbot-nginx

# Get certificate (replace with your domain)
sudo certbot --nginx -d yourdomain.com -d www.yourdomain.com

# Auto-renewal is configured automatically
# Test renewal
sudo certbot renew --dry-run
```

---

## Firewall Management

```bash
# Check firewall status
sudo ufw status

# Allow specific ports
sudo ufw allow 22/tcp    # SSH
sudo ufw allow 80/tcp    # HTTP
sudo ufw allow 443/tcp   # HTTPS

# Enable firewall
sudo ufw enable
```

---

## Server Maintenance

```bash
# Update system packages
sudo apt update && sudo apt upgrade -y

# Clean old packages
sudo apt autoremove -y

# Check disk usage
df -h

# Check memory usage
free -h

# Check CPU usage
top
```

---

## Useful Aliases (Add to ~/.bashrc)

```bash
# Add these to ~/.bashrc for quick commands
alias aiauditor-logs='sudo journalctl -u aiauditor -f'
alias aiauditor-status='sudo systemctl status aiauditor'
alias aiauditor-restart='sudo systemctl restart aiauditor'
alias aiauditor-deploy='cd /var/www/aiauditor && ./backend/deploy.sh'
alias nginx-reload='sudo systemctl reload nginx'
alias nginx-test='sudo nginx -t'

# Apply changes
source ~/.bashrc
```

---

## Environment Variables Reference

Your `.env` file should contain:

```bash
FLASK_ENV=production
FLASK_PORT=5000
POSTGRES_HOST=postgres-aiaudit-do-user-27323449-0.i.db.ondigitalocean.com
POSTGRES_PORT=25060
POSTGRES_DATABASE=defaultdb
POSTGRES_USER=doadmin
POSTGRES_PASSWORD=AVNS_xN3rQSxDjcg1g3uxroo
STORAGE_PATH=/var/www/uploads
GEMINI_API_KEY=AIzaSyCCzyUZ6i7yHrTzNONeFVQUUiYef6DI-Jc
ADMIN_USERNAME=admin
ADMIN_PASSWORD=win123
```

---

## Important Paths

```
Application Root:     /var/www/aiauditor
Backend:              /var/www/aiauditor/backend
Frontend Dist:        /var/www/aiauditor/frontend/frontend-app/dist/frontend-app/browser
Uploads:              /var/www/uploads
Virtual Environment:  /var/www/aiauditor/backend/venv
Nginx Config:         /etc/nginx/sites-available/aiauditor
Systemd Service:      /etc/systemd/system/aiauditor.service
Backend Logs:         /var/log/aiauditor/
Nginx Logs:           /var/log/nginx/
```

---

## Health Checks

```bash
# Backend API
curl http://localhost:5000/
curl http://localhost:5000/api/health

# Frontend
curl http://localhost/

# Database
cd /var/www/aiauditor/backend
source venv/bin/activate
python3 -c "import db_client_postgres as db; print(db.test_connection())"
```

---

## Performance Monitoring

```bash
# Check system load
uptime

# Monitor processes
htop

# Check service resource usage
sudo systemctl status aiauditor
ps aux | grep gunicorn

# Check Nginx connections
sudo ss -tulpn | grep nginx
```
