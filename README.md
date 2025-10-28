# AI Auditor - Automated Compliance Monitoring System

An intelligent system that automatically monitors websites for compliance with business rules, SOPs, and regulatory requirements using AI-powered analysis.

## 🌐 Live Application

- **Frontend**: https://nxthire-funnelflow.web.app
- **Backend API**: https://ai-auditor-backend-660258608606.us-central1.run.app
- **Firebase Console**: https://console.firebase.google.com/project/nxthire-funnelflow/overview

## 📋 Features

- **Website Monitoring**: Add and track multiple websites for compliance
- **Rule Management**: Define custom business rules and upload SOPs (PDF/TXT)
- **AI Analysis**: Powered by Google Gemini AI for intelligent compliance checking
- **Real-time Alerts**: Get notified of compliance violations and improvements
- **Detailed Reports**: View comprehensive analysis reports for each website
- **Supabase Integration**: Secure data storage and file management

## 🏗️ Architecture

### Frontend
- **Framework**: Angular 20
- **Hosting**: Firebase Hosting
- **Features**: Modern SPA with routing, reactive forms, and responsive design

### Backend
- **Framework**: Flask (Python 3.11)
- **Hosting**: Google Cloud Run
- **Database**: Supabase (PostgreSQL)
- **Storage**: Supabase Storage
- **AI Engine**: Google Gemini 2.0 Flash

## 🚀 Quick Start

### Prerequisites
- Node.js 20+ and npm
- Python 3.11+
- Firebase CLI
- Google Cloud SDK

### Local Development

#### Backend
```bash
cd backend
pip install -r requirements.txt
# Copy env.example and configure your environment variables
python app.py
```

#### Frontend
```bash
cd frontend/frontend-app
npm install
npm start
```

## 📦 Deployment

See [DEPLOYMENT.md](./DEPLOYMENT.md) for detailed deployment instructions.

### Quick Deploy

**Backend (Cloud Run):**
```bash
cd backend
gcloud run deploy ai-auditor-backend --source . --region=us-central1
```

**Frontend (Firebase Hosting):**
```bash
cd frontend/frontend-app
npm run build -- --configuration=production
cd ../..
firebase deploy --only hosting
```

## 🔑 Environment Variables

### Backend
- `SUPABASE_URL`: Your Supabase project URL
- `SUPABASE_SERVICE_KEY`: Supabase service role key
- `SUPABASE_BUCKET`: Storage bucket name (default: sop_files)
- `GEMINI_API_KEY`: Google Gemini API key

## 📚 API Endpoints

### Websites
- `GET /api/websites` - List all monitored websites
- `POST /api/websites` - Add a new website
- `DELETE /api/websites/:id` - Remove a website

### Rules & SOPs
- `GET /api/rules` - Get all rules and SOPs
- `POST /api/rules` - Add a new rule
- `DELETE /api/rules/:id` - Delete a rule
- `POST /api/sop/upload` - Upload SOP file (PDF/TXT)

### Analysis
- `POST /api/analyze/:website_id` - Trigger compliance analysis
- `GET /api/analysis` - Get all analysis reports
- `GET /api/alerts` - Get all alerts

### Health Check
- `GET /` - Backend health check

## 🛠️ Tech Stack

### Frontend
- Angular 20
- TypeScript
- RxJS
- Axios for HTTP requests
- CSS3 with modern layouts

### Backend
- Flask 3.1
- Flask-CORS
- Supabase Python Client
- Beautiful Soup 4 (web scraping)
- PDFPlumber (PDF parsing)
- Google Gemini AI
- Gunicorn (production server)

### Infrastructure
- Firebase Hosting
- Google Cloud Run
- Supabase (Database + Storage)
- Google Cloud Build
- Artifact Registry

## 📊 Project Structure

```
AIAuditer/
├── backend/
│   ├── src/
│   │   ├── gemini_integration.py
│   │   ├── scraper.py
│   │   └── sop_parser.py
│   ├── app.py
│   ├── requirements.txt
│   ├── Dockerfile
│   └── .dockerignore
├── frontend/
│   └── frontend-app/
│       ├── src/
│       │   ├── app/
│       │   │   ├── auth/
│       │   │   ├── dashboard/
│       │   │   └── mangaement/
│       │   └── environments/
│       ├── angular.json
│       └── package.json
├── firebase.json
├── .firebaserc
├── DEPLOYMENT.md
└── README.md
```

## 🔒 Security

- Environment variables stored securely in Cloud Run
- Supabase Row Level Security (RLS) enabled
- CORS configured for frontend domain
- Service authentication via Supabase service key

## 🐛 Troubleshooting

See [DEPLOYMENT.md](./DEPLOYMENT.md) for common issues and solutions.

## 📝 License

This project is private and confidential.

## 👥 Team

Developed by NxtWave Tech Team

---

*For detailed deployment instructions, see [DEPLOYMENT.md](./DEPLOYMENT.md)*

