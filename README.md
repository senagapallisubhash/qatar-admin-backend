# Qatar Foundation Admin Portal - Backend

This is a Flask-based backend system built for the Qatar Foundation Admin Portal assignment. It provides authentication, session management, and full CRUD functionality for managing opportunities.

---

## 🚀 Tech Stack

- Python 3.x
- Flask
- Flask-SQLAlchemy
- Flask-Login
- SQLite (database)

---

## 📌 Features

### 🔐 Authentication
- Admin Signup
- Admin Login
- Logout
- Forgot Password (token-based reset with expiry)

### 🧑‍💼 Opportunity Management (CRUD)
- Create Opportunity
- View All Opportunities (admin-specific)
- View Single Opportunity
- Update Opportunity
- Delete Opportunity

### 🔒 Security
- Password hashing using Werkzeug
- Session-based authentication using Flask-Login
- Each admin can access only their own data

---

## 📂 Project Structure
qatar-admin-backend/
│
├── app.py # Main Flask app
├── config.py # Configuration settings
├── models.py # Database models
├── routes.py # API routes (auth + CRUD)
├── instance/
│ └── site.db # SQLite database (auto-created)
│
└── venv/ # Virtual environment (DO NOT PUSH TO GITHUB)
## ⚙️ Setup Instructions

### 1. Clone repository
```bash
git clone https://github.com/your-username/qatar-admin-backend.git
cd qatar-admin-backend


python -m venv venv
venv\Scripts\activate   # Windows

Install dependencies
pip install flask flask-sqlalchemy flask-login

Run application
python app.py

API Endpoints
Authentication
POST /signup → Register admin
POST /login → Login admin
POST /logout → Logout admin
POST /forgot-password → Request reset link
POST /reset-password/<token> → Reset password
Opportunities
GET /opportunities → Get all opportunities
POST /opportunities → Create opportunity
GET /opportunities/<id> → Get single opportunity
PUT /opportunities/<id> → Update opportunity
DELETE /opportunities/<id> → Delete opportunity
🧪 Testing Flow
Signup
Login
Create Opportunity
Get Opportunities
Update Opportunity
Delete Opportunity

