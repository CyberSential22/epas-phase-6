# Automated Event Planner and Approval System - Phase 6

[![Python](https://img.shields.io/badge/Python-3.8+-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-2.x-000000?logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-14+-336791?logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![Security Hardened](https://img.shields.io/badge/Security-Hardened-success?logo=google-cloud&logoColor=white)](#)
[![AI-Assisted](https://img.shields.io/badge/AI-Assisted-blueviolet?logo=google-gemini&logoColor=white)](#)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## 📋 Executive Summary
The **Automated Event Planner and Approval System (EPAS)** is a digital transformation initiative designed for **JNU Jaipur**. This project replaces legacy paper-based approval workflows with a transparent, efficient, and secure digital platform. By digitizing institutional workflows, EPAS ensures accountability, reduces administrative overhead, and provides real-time tracking of event approvals.

**Phase 6** introduces critical **Security Hardening**, **Workflow Refinements**, and production-readiness enhancements, ensuring the platform is resilient against common web vulnerabilities and optimized for institutional scale.

## 🚀 Phase 6 Scope: Security & Refinement
This repository contains the "Security Hardening and Workflow Refinement" updates, focusing on:
- **Robust Security**: Implementation of CSRF protection, Rate Limiting (Login & Forms), and Session security enhancements.
- **Enhanced Validation**: Server-side input validation and sanitization (using WTForms & Bleach).
- **Workflow Maturity**: Edge case handling for event editing, withdrawal processes, and administrative escalation.
- **Cloud Readiness**: Optimized configurations for Vercel, Render, and Supabase deployment.

## 🛠️ Tech Stack
- **Backend**: Python 3.8+, Flask 2.x, SQLAlchemy, Gunicorn
- **Frontend**: Jinja2, HTML5, CSS3, JavaScript (Vanilla)
- **Security**: Flask-WTF (CSRF), Flask-Limiter (Rate Limiting), Werkzeug (Hashing)
- **Database**: PostgreSQL (Supabase)
- **Deployment**: Vercel (Frontend Proxy), Render (Backend)

## 📂 Project Structure
```text
.
├── app/                  # Application Logic
│   ├── blueprints/       # Modular Route Groups (Auth, Events, Admin, etc.)
│   ├── models/           # SQLAlchemy Database Models
│   ├── static/           # CSS, JS, and Image Assets
│   ├── templates/        # Jinja2 HTML Templates
│   └── utils/            # Helper Functions (Logger, Audit Logs)
├── instance/             # Local Database & Instance-Specific Files
├── tests/                # Unit & Integration Tests
├── config.py             # Configuration Management
├── requirements.txt      # Python Dependencies
├── run.py                # Application Entry Point
└── vercel.json           # Frontend Proxy Configuration
```

## ⚙️ Installation & Setup

1. **Clone the Repository**
   ```bash
   git clone https://github.com/CyberSential22/epas-phase-6.git
   cd epas-phase-6
   ```

2. **Create a Virtual Environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment Configuration**
   Create a `.env` file in the root directory:
   ```env
   FLASK_APP=run.py
   FLASK_ENV=development
   SECRET_KEY=your-secret-key
   DATABASE_URL=postgresql://user:password@host:port/dbname
   ```

5. **Run Locally**
   ```bash
   flask run
   ```

## 🌐 Deployment Overview
The system is architected for modern cloud deployment:
- **Vercel**: Handles the frontend entry point and proxies requests to the backend.
- **Render**: Hosts the Flask application (Gunicorn worker).
- **Supabase**: Provides a managed PostgreSQL database environment.

## 🤝 Acknowledgments
Developed by the Project Team at **JNU Jaipur**:
- **Kashif Shaikh**
- **Aditya Gond**
- **Yaduvansh Singh Ranawat**

Guided by: **Ms. Saumya**

*Adherence to Section 6.5: This project utilizes AI-assisted tools for research and debugging while maintaining full student ownership of core design and architecture.*

## 📄 License
This project is licensed under the MIT License - see the `LICENSE` file for details.
