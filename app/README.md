# Backend User Authentication System

## 📌 Project Overview
This project is a backend application built using **FastAPI** that provides secure user registration and login functionality using **JWT authentication**. It demonstrates backend development skills such as API creation, database management, and security best practices.

---

## 🛠️ Tech Stack
- Python 3.13
- FastAPI
- SQLite
- SQLAlchemy
- Pydantic
- JWT (python-jose)
- Passlib (pbkdf2_sha256)

---

## ✨ Features
- User Registration
- Secure Password Hashing
- User Login with JWT Authentication
- Input Validation
- API Documentation using Swagger
- SQLite Database Integration

---

## 🚀 How to Run the Project

### 1️⃣ Clone the repository
```bash
git clone <your-github-repo-link>
cd backend-challenge

2. Create and activate virtual environment
python -m venv venv
venv\Scripts\activate

3. Install dependencies
pip install -r requirements.txt

4. Run the server
uvicorn app.main:app --reload

5. Open API documentation
http://127.0.0.1:8000/docs

API Endpoints
User Registration
POST /users/register

User Login
POST /users/login

Protected Route
GET /users/me