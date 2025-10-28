# AI Auditor - Deployment Documentation

## 🚀 Deployment Overview

This document describes the deployment configuration for the AI Auditor application.

### Project Information
- **Firebase Project ID**: `nxthire-funnelflow`
- **Project Number**: `660258608606`
- **Frontend Hosting URL**: https://nxthire-funnelflow.web.app
- **Backend API URL**: https://ai-auditor-backend-660258608606.us-central1.run.app
- **Firebase Console**: https://console.firebase.google.com/project/nxthire-funnelflow/overview

---

## 📦 Architecture

### Frontend
- **Framework**: Angular 20
- **Hosting**: Firebase Hosting
- **Build Output**: `frontend/frontend-app/dist/frontend-app`

### Backend
- **Framework**: Flask (Python 3.11)
- **Hosting**: Google Cloud Run (us-central1)
- **Container**: Built using Dockerfile
- **Database**: Supabase (PostgreSQL)
- **Storage**: Supabase Storage (for SOP files)

---

## 🔧 Environment Variables

### Backend (Cloud Run)
The following environment variables are configured on Cloud Run:

```bash
GEMINI_API_KEY=AIzaSyCCzyUZ6i7yHrTzNONeFVQUUiYef6DI-Jc
SUPABASE_URL=https://expdwbhthtxroqkhpiml.supabase.co
SUPABASE_SERVICE_KEY=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImV4cGR3Ymh0aHR4cm9xa2hwaW1sIiwicm9sZSI6InNlcnZpY2Vfcm9sZSIsImlhdCI6MTc2MDQ5MzIzOSwiZXhwIjoyMDc2MDY5MjM5fQ.83LfT6Bc5DTfh_JrRicTwEb_J8YWBktSgZ5pTEeK-Sw
SUPABASE_BUCKET=sop_files
```

### Frontend (Environment Configuration)
- **Development**: Uses `src/environments/environment.ts`
- **Production**: Uses `src/environments/environment.prod.ts`

---

## 🛠️ Deployment Commands

### Prerequisites
```bash
# Install Firebase CLI (if not already installed)
npm install -g firebase-tools

# Login to Firebase
firebase login

# Login to Google Cloud
gcloud auth login

# Set the project
gcloud config set project nxthire-funnelflow
```

### Deploy Backend to Cloud Run

1. Navigate to the backend directory:
```bash
cd backend
```

2. Deploy to Cloud Run:
```bash
gcloud run deploy ai-auditor-backend \
  --source . \
  --region=us-central1 \
  --allow-unauthenticated \
  --platform=managed
```

3. Update environment variables (if needed):
```bash
gcloud run services update ai-auditor-backend \
  --region=us-central1 \
  --set-env-vars="GEMINI_API_KEY=your_key,SUPABASE_URL=your_url,SUPABASE_SERVICE_KEY=your_key,SUPABASE_BUCKET=sop_files"
```

### Deploy Frontend to Firebase Hosting

1. Navigate to the frontend directory:
```bash
cd frontend/frontend-app
```

2. Install dependencies:
```bash
npm install
```

3. Build the production version:
```bash
npm run build -- --configuration=production
```

4. Deploy to Firebase Hosting:
```bash
cd ../..
firebase deploy --only hosting
```

---

## 📋 Files Created for Deployment

### Backend
- `backend/Dockerfile` - Container configuration for Cloud Run
- `backend/.dockerignore` - Files to exclude from Docker build
- `backend/.gcloudignore` - Files to exclude from gcloud deployment
- `backend/requirements.txt` - Updated with all dependencies (beautifulsoup4, supabase)

### Frontend
- `frontend/frontend-app/src/environments/environment.prod.ts` - Production environment configuration
- `frontend/frontend-app/angular.json` - Updated with file replacements for production build

### Firebase
- `.firebaserc` - Firebase project configuration
- `firebase.json` - Firebase Hosting configuration

---

## 🔐 Security Notes

1. **Backend**: Currently deployed with `--allow-unauthenticated` flag. Consider adding authentication for production.
2. **CORS**: Flask-CORS is enabled for all origins. Consider restricting to your frontend domain in production.
3. **Environment Variables**: Stored securely in Cloud Run. Never commit `.env` files to version control.

---

## 📊 Monitoring & Logs

### Backend Logs
```bash
gcloud run logs read ai-auditor-backend --region=us-central1
```

Or view in console:
https://console.cloud.google.com/run/detail/us-central1/ai-auditor-backend/logs

### Frontend Analytics
View in Firebase Console:
https://console.firebase.google.com/project/nxthire-funnelflow/hosting

---

## 🔄 Update Deployment

### Update Backend
```bash
cd backend
gcloud run deploy ai-auditor-backend \
  --source . \
  --region=us-central1 \
  --allow-unauthenticated \
  --platform=managed
```

### Update Frontend
```bash
cd frontend/frontend-app
npm run build -- --configuration=production
cd ../..
firebase deploy --only hosting
```

---

## 🐛 Troubleshooting

### Backend Not Responding
1. Check logs: `gcloud run logs read ai-auditor-backend --region=us-central1`
2. Verify environment variables are set correctly
3. Check Supabase connection is working

### Frontend Not Loading
1. Clear browser cache
2. Check browser console for errors
3. Verify backend URL in environment.prod.ts
4. Redeploy: `firebase deploy --only hosting`

### CORS Errors
1. Verify Flask-CORS is configured correctly in app.py
2. Check that backend URL in frontend matches deployed URL

---

## 📞 Support

For issues or questions:
- Check Cloud Run logs for backend issues
- Check browser console for frontend issues
- Verify all environment variables are set correctly
- Ensure Supabase credentials are valid

---

## ✅ Deployment Checklist

- [x] Backend deployed to Cloud Run
- [x] Environment variables configured on Cloud Run
- [x] Frontend built in production mode
- [x] Frontend deployed to Firebase Hosting
- [x] Backend URL updated in frontend environment
- [x] All APIs enabled (Cloud Run, Cloud Build, Artifact Registry)
- [x] Firebase project linked correctly

---

*Last Updated: October 22, 2025*

