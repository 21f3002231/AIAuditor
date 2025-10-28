#!/bin/bash
# =======================================================================
# AI Auditor - Digital Ocean Server Setup Script
# This script sets up a fresh Ubuntu 22.04 LTS server for deployment
# =======================================================================

set -e  # Exit on any error

echo "🚀 Starting AI Auditor Server Setup..."
echo "========================================"

# Update system packages
echo "📦 Updating system packages..."
sudo apt update && sudo apt upgrade -y

# Install essential tools
echo "🔧 Installing essential tools..."
sudo apt install -y git curl wget build-essential software-properties-common

# Install Python 3.11
echo "🐍 Installing Python 3.11..."
sudo add-apt-repository ppa:deadsnakes/ppa -y
sudo apt update
sudo apt install -y python3.11 python3.11-venv python3.11-dev python3-pip

# Set Python 3.11 as default
sudo update-alternatives --install /usr/bin/python3 python3 /usr/bin/python3.11 1

# Install Node.js 20 (for Angular frontend)
echo "📦 Installing Node.js 20..."
curl -fsSL https://deb.nodesource.com/setup_20.x | sudo -E bash -
sudo apt install -y nodejs

# Install Nginx
echo "🌐 Installing Nginx..."
sudo apt install -y nginx

# Install PostgreSQL client tools
echo "🗄️ Installing PostgreSQL client..."
sudo apt install -y postgresql-client

# Create application directories
echo "📁 Creating application directories..."
sudo mkdir -p /var/www/aiauditor
sudo mkdir -p /var/www/uploads
sudo chown $USER:$USER /var/www/aiauditor
sudo chown www-data:www-data /var/www/uploads
sudo chmod 755 /var/www/uploads

# Clone repository (you'll need to replace with your actual repo)
echo "📥 Ready to clone repository..."
echo "⚠️  Please run: cd /var/www/aiauditor && git clone YOUR_REPO_URL ."

# Setup virtual environment for backend
echo "🐍 Setting up Python virtual environment..."
cd /var/www/aiauditor
if [ -d "backend" ]; then
    cd backend
    python3.11 -m venv venv
    source venv/bin/activate
    
    if [ -f "requirements.txt" ]; then
        pip install --upgrade pip
        pip install -r requirements.txt
        echo "✅ Python dependencies installed"
    fi
    deactivate
fi

# Configure firewall
echo "🔒 Configuring firewall..."
sudo ufw allow OpenSSH
sudo ufw allow 'Nginx Full'
sudo ufw --force enable

# Verify installations
echo ""
echo "✅ Installation Summary:"
echo "========================"
python3 --version
node --version
npm --version
nginx -v
psql --version

echo ""
echo "🎉 Server setup complete!"
echo ""
echo "📋 Next Steps:"
echo "1. Clone your repository to /var/www/aiauditor"
echo "2. Copy backend/.env file with your credentials"
echo "3. Initialize database: psql -h YOUR_DB_HOST -U doadmin -d defaultdb -f backend/schema.sql"
echo "4. Create Nginx configuration: sudo cp deployment/nginx-aiauditor.conf /etc/nginx/sites-available/aiauditor"
echo "5. Create systemd service: sudo cp deployment/aiauditor.service /etc/systemd/system/"
echo "6. Start services: sudo systemctl start aiauditor && sudo systemctl start nginx"
echo ""
