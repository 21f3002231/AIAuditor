#!/bin/bash
# =======================================================================
# AI Auditor - Deployment Script
# Deploys updates to the Digital Ocean server
# =======================================================================

set -e  # Exit on any error

echo "🚀 Deploying AI Auditor Updates..."
echo "===================================="

# Pull latest code
echo "📥 Pulling latest code from git..."
git pull origin master

# Update backend
echo "🔄 Updating backend..."
cd /var/www/aiauditor/backend
source venv/bin/activate
pip install -r requirements.txt
deactivate

# Update frontend
echo "🔄 Building frontend..."
cd /var/www/aiauditor/frontend/frontend-app
npm install
npm run build -- --configuration=production

# Restart services
echo "♻️ Restarting services..."
sudo systemctl restart aiauditor
sudo systemctl reload nginx

# Check status
echo "✅ Checking service status..."
sudo systemctl status aiauditor --no-pager

echo ""
echo "🎉 Deployment complete!"
echo ""
echo "📊 Service Status:"
sudo systemctl is-active aiauditor && echo "✅ Backend: Running" || echo "❌ Backend: Stopped"
sudo systemctl is-active nginx && echo "✅ Nginx: Running" || echo "❌ Nginx: Stopped"
echo ""
