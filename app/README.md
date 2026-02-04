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

# FastAPI User Management System (Live Backend)

## Live API

[https://fastapi-user-management-smi8.onrender.com/docs](https://fastapi-user-management-smi8.onrender.com/docs)

You can test all endpoints directly from Swagger UI.
# Project Overview

This project is a production-style backend system built using FastAPI that implements secure authentication, role-based authorization, and full CRUD operations.

It demonstrates real-world backend engineering practices including:

* JWT-based authentication
* Role-based access control (Admin/User)
* Protected API routes
* Database relationships
* Ownership-based data access
* Cloud deployment

This project is designed to reflect how modern backend systems are structured in real applications.

# Architecture 

Authentication vs Authorization separation
Admin & User roles
Foreign key relationships
Secure password hashing
Token-protected endpoints
Modular code structure

## Tech Stack

Backend:  FastAPI
Language: Python
Database: SQLite
ORM: SQLAlchemy
Authentication: JWT (python-jose)
Password Security: Passlib (pbkdf2_sha256)
Deployment: Render


## Key Features
 Authentication System
* User Registration
* Secure Password Hashing
* JWT-based Login
* Token Validation

 Role-Based Access Control

The system supports multiple user roles:

User:
* Create applications
* View own applications
* Update own data
* Delete own data

Admin:
* View ALL applications
* Override ownership restrictions

 Application Management (Full CRUD)
* Create Application
* Read Applications
* Update Application
* Delete Application

Each application is securely linked to its owner via database relationships.

## API Endpoints
Authentication :
POST /users/register
POST /users/login

Protected User Route:
GET /users/me

Application Routes (JWT Required):

POST   /applications
GET    /applications
PUT    /applications/{id}
DELETE /applications/{id}


##  Running Locally
Clone Repository -
git clone https://github.com/VishrutiMurudkar/fastapi-user-management.git
cd fastapi-user-management


Creating Virtual Environment -
python -m venv venv
venv\Scripts\activate

Installing Dependencies -
pip install -r requirements.txt

Run Server -
uvicorn app.main:app --reload

Visit:
http://127.0.0.1:8000/docs

# How to Test the System ?

1. Register a user
2. Login to receive JWT token
3. Authorize via Swagger
4. Access protected endpoints
5. Create and manage applications


# What This Project Demonstrates :

This project showcases my ability to:

 Design secure backend systems
 Implement authentication & authorization
 Build RESTful APIs
 Structure scalable backend architecture
 Deploy production-ready services


# Future Improvements
* PostgreSQL integration
* Docker containerization
* CI/CD pipeline
* Refresh tokens
* Rate limiting



# Author
Vishruti Murudkar,

I built a production-style backend system using FastAPI that implements secure authentication and role-based authorization.

The system uses JWT for login sessions and hashed passwords for security. I designed it with two roles — users and admins — where users can manage their own applications while admins have visibility over all records.

I structured the backend using SQLAlchemy with proper database relationships and implemented full CRUD operations with protected routes.

One key focus was designing ownership-based data access so that users cannot modify others’ data, which reflects real-world backend security practices.

I also deployed the API live on Render, making it publicly testable. This project helped me strengthen my understanding of backend architecture, authentication flows, and production deployment.

One challenge I faced was implementing role-based access securely without breaking the API structure. I had to carefully design the authorization logic so that admins could access all data while regular users were restricted to their own records.

Another learning moment was deploying the backend handling dependencies, environment setup, and ensuring the server started correctly in the cloud environment helped me understand how production deployment differs from local development.

These challenges significantly improved my debugging skills and strengthened my understanding of real-world backend systems.

