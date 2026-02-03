# College Information Portal

Django-based college management system with student management, attendance tracking, course management, and modern admin interface.

## Quick Start

### 1. Setup Project
```bash
# Extract project files and navigate to folder
cd college-information-portal-main

# Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate   # Windows

# Install dependencies
pip install -r requirements.txt
```

### 2. Setup Database & Admin
```bash
# Run migrations
python manage.py migrate

# Create admin user with default credentials
python setup_admin.py

# Collect static files
python manage.py collectstatic --noinput
```

### 3. Run Server
```bash
python manage.py runserver 8080
```

## Access Application

- **Website**: http://127.0.0.1:8080/
- **Admin Panel**: http://127.0.0.1:8080/admin/
- **Login Page**: http://127.0.0.1:8080/users/login-selection/

## Default Login Credentials

### Admin Access
- **Email**: admin@shankerdev.edu
- **Password**: adminpassword123
- **Access**: Full admin dashboard and system management

### Sample Users (if backup.json loaded)
```bash
# Load sample data (optional)
python manage.py loaddata backup.json
```

## Features

- **User Management**: Students, Teachers, Admin roles
- **Attendance System**: Track student/teacher attendance  
- **Course Management**: Courses, assignments, exam schedules
- **Notifications**: Send notifications to users
- **Fee Management**: Track student fees
- **Modern Admin**: Django Jazzmin interface

## One-Line Setup (Alternative)
```bash
# Automated setup script
chmod +x setup.sh && ./setup.sh
```

## Troubleshooting

**Module errors**: `pip install -r requirements.txt`  
**Database errors**: `python manage.py migrate`  
**Static files**: `python manage.py collectstatic --noinput`

## Requirements

- Python 3.8+
- Django 6.0.1
- SQLite (default) or PostgreSQL/MySQL
