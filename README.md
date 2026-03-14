# 🏥 HealthGuard — Wellness & Preventive Care Portal

## 🏆 HCL Tech Hackathon 2025 - MVP Submission
**Team:** Full Stack Python Developers  
**Sprint:** 2 (Refinement & Deployment)  
**Status:** ✅ Complete

## 🚀 Features Implemented
1. **Secure Authentication:** JWT-based, Password Strength Validation, Role-Based Access (Patient/Provider).
2. **Patient Dashboard:** Wellness Goals, Preventive Reminders, Health Tips.
3. **Provider Dashboard:** Patient Compliance Overview, Audit Logs.
4. **Profile Management:** Edit Allergies, Medications, Personal Info.
5. **Security:** HIPAA-compliant Audit Logging, CORS, Input Validation.
6. **CI/CD:** GitHub Actions for Automated Testing & Build.

## 🛠 Tech Stack
- **Frontend:** React.js (Vite), CSS Modules, Axios
- **Backend:** Python FastAPI, Uvicorn, Gunicorn
- **Database:** MongoDB Atlas (NoSQL)
- **Auth:** JWT (Python-Jose)
- **Testing:** Pytest, React Testing Library
- **Deployment:** Vercel (Frontend), Render (Backend)

## 🏃 Local Setup (No Docker)

### Prerequisites
- Python 3.9+
- Node.js 18+
- MongoDB Atlas URI

### 1. Backend Setup
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
# Create .env file with MONGODB_URL and JWT_SECRET
uvicorn app.main:app --reload