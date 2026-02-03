🔐 Secure User Authentication System (FastAPI)

A secure, end-to-end user authentication system built using FastAPI, demonstrating modern authentication and authorization mechanisms such as JWT, password hashing, role-based access control, password reset, and a simple web interface.

This project is designed to showcase secure backend development practices aligned with real-world applications and OWASP recommendations.

🚀 Features

User Signup & Login

Secure Password Hashing using Argon2

JWT-based Authentication

Protected Routes

Role-Based Access Control (RBAC)

Password Reset with Expiry Tokens

SQLite Database (file-based)

Simple Web Frontend (HTML + CSS + JS)

Secure Git Practices (.gitignore)

🧠 Architecture Overview
Browser (HTML/CSS/JS)
        |
        |  REST API Calls
        v
FastAPI Backend
        |
        |-- Argon2 Password Hashing
        |-- JWT Token Issuance & Validation
        |-- RBAC Enforcement
        |-- Password Reset Tokens
        |
SQLite Database

🛠️ Technologies Used

Backend: Python, FastAPI

Authentication: JWT (PyJWT)

Password Security: Argon2 (Passlib)

Database: SQLite

Frontend: HTML, CSS, JavaScript

Environment: Kali Linux

Version Control: Git & GitHub

📂 Project Structure
auth_system/
│
├── main.py            # FastAPI application
├── security.py        # Hashing, JWT utilities
├── database.py        # Database initialization
├── users.db           # SQLite DB (ignored in Git)
│
├── static/
│   ├── index.html     # Frontend UI
│   ├── style.css      # Styling
│   └── script.js      # Frontend logic
│
├── .gitignore
└── venv/              # Virtual environment (ignored)

🔐 API Endpoints
Authentication

POST /api/signup – Register a new user

POST /api/login – Authenticate user and issue JWT

Protected Routes

GET /api/profile – Returns user details (JWT required)

GET /api/admin – Admin-only route (RBAC)

Password Reset

POST /api/reset-request – Generate password reset token

POST /api/reset-password – Reset password using token

🌐 Web Interface

The project includes a simple frontend to demonstrate:

User Signup

User Login

JWT-protected Profile access

Password Reset flow

Access the website at:

http://127.0.0.1:8000

🔒 Security Highlights

Passwords are never stored in plaintext

Uses Argon2, a memory-hard hashing algorithm

JWT tokens are validated on every protected request

Password reset tokens are time-bound and single-use

Sensitive files (users.db, venv/) are excluded from GitHub

🧪 Demo Credentials (Example)
Email: user@test.com
Password: NewPass@123

⚠️ Disclaimer

This project is intended for educational and demonstration purposes only.
It is not production-ready and does not include features such as HTTPS, email delivery, or secure key vaults.

📌 Use Cases

Internship / College Projects

Learning Authentication & Authorization

Backend Security Demonstrations

Interview & Viva Preparation

👨‍💻 Author

Developed as part of a cybersecurity and backend development learning project, focusing on secure authentication system design.
