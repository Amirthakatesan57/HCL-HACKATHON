# 🏥 HealthGuard - Wellness & Preventive Care Portal

## 🚀 Milestone 2 Status
- [x] Authentication (JWT)
- [x] Patient Dashboard & Goals
- [x] Provider Dashboard & Compliance
- [x] Profile Management
- [x] Audit Logging (HIPAA Basic)
- [x] CI/CD Pipeline

## 🛠 Tech Stack
- **Frontend:** React + Vite
- **Backend:** FastAPI (Python)
- **Database:** MongoDB Atlas
- **Auth:** JWT (JSON Web Tokens)
- **DevOps:** Docker, GitHub Actions

## 🏃 Quick Start
1. **Clone Repo**
2. **Setup Env:** Copy `.env.example` to `.env` and fill MongoDB URL.
3. **Run Docker:** `docker-compose up --build`
4. **Access:**
   - Frontend: `http://localhost:5173`
   - API Docs: `http://localhost:8000/docs`

## 🧪 Testing
- Backend: `cd backend && pytest`
- Frontend: `cd frontend && npm test`

## 🔒 Security Features
- Password Hashing (Bcrypt)
- JWT Role-Based Access Control
- Audit Logs for Data Access