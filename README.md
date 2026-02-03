# College Information Portal

A comprehensive Django-based web application for managing college operations including student management, attendance tracking, course management, and administrative functions with a modern Jazzmin admin interface.

## Features

- User Management: Students, Teachers, and Admin roles
- Attendance System: Track student and teacher attendance
- Course Management: Manage courses, assignments, and exam schedules
- Notification System: Send notifications to users
- Fee Management: Track and manage student fees
- Modern Admin Panel: Django Jazzmin for enhanced admin experience
- Responsive Design: Mobile-friendly interface

## Prerequisites

- Python 3.8 or higher
- pip (Python package installer)
- Git (optional, for cloning)

## Quick Setup

### Option 1: Automated Setup (Recommended)

```bash
# Download and extract the zip file
# Extract to a folder (e.g., college-information-portal-main)
cd college-information-portal-main

# Run the setup script
chmod +x setup.sh
./setup.sh
```

### Option 2: Manual Setup

1. **Download and Extract**
   - Download the project zip file
   - Extract to your desired location
   - Open terminal/command prompt in the extracted folder

2. **Create Virtual Environment**
```bash
python3 -m venv venv
```

3. **Activate Virtual Environment**
```bash
# On Linux/Mac
source venv/bin/activate

# On Windows
venv\Scripts\activate
```

4. **Install Dependencies**
```bash
pip install -r requirements.txt
```

5. **Run Migrations**
```bash
python manage.py migrate
```

6. **Create Superuser (Admin)**
```bash
python manage.py createsuperuser
```

7. **Collect Static Files**
```bash
python manage.py collectstatic --noinput
```

8. **Run Development Server**
```bash
python manage.py runserver 8080
```

## Access the Application

- Main Website: http://127.0.0.1:8080/
- Admin Panel (Jazzmin): http://127.0.0.1:8080/admin/
- Login Selection: http://127.0.0.1:8080/users/login-selection/

## Default User Roles

### Admin Login
- Access admin dashboard and Jazzmin admin panel
- Manage all users, courses, and system settings
- Send notifications and manage fees

### Teacher Login
- Mark student attendance
- Create and manage assignments
- Track own attendance
- View student information

### Student Login
- View attendance records
- Submit assignments
- Check fee status
- View notifications and exam schedules

## Key Dependencies

- Django 6.0.1: Web framework
- django-jazzmin 3.0.1: Modern admin interface
- django-widget-tweaks: Form styling
- twilio: SMS notifications

## Configuration

### Database
- Default: SQLite (db.sqlite3)
- For production: Configure PostgreSQL/MySQL in settings.py

### Static Files
- Development: Served by Django
- Production: Configure web server (Nginx/Apache)

### Media Files
- Stored in media/ directory
- Includes assignments, exam routines, submissions

## Jazzmin Admin Features

- Modern, responsive admin interface
- Custom branding for "College Information Portal"
- Organized navigation with Font Awesome icons
- Enhanced user experience with horizontal tabs
- Search functionality across models

## Development

### Adding New Features
1. Create new Django apps: `python manage.py startapp appname`
2. Add to `INSTALLED_APPS` in settings.py
3. Create models, views, templates
4. Run migrations: `python manage.py makemigrations && python manage.py migrate`

### Database Management
```bash
# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Load sample data (if available)
python manage.py loaddata backup.json
```

## Troubleshooting

### Common Issues

1. **Module not found errors**
   ```bash
   pip install -r requirements.txt
   ```

2. **Database errors**
   ```bash
   python manage.py migrate
   ```

3. **Static files not loading**
   ```bash
   python manage.py collectstatic --noinput
   ```

4. **Permission errors on setup.sh**
   ```bash
   chmod +x setup.sh
   ```

### Environment Issues
- Ensure Python 3.8+ is installed
- Activate virtual environment before running commands
- Check that all dependencies are installed

## Production Deployment

1. **Environment Variables**
   - Set `DEBUG = False`
   - Configure `ALLOWED_HOSTS`
   - Set secure `SECRET_KEY`

2. **Database**
   - Use PostgreSQL/MySQL instead of SQLite
   - Configure database settings

3. **Static Files**
   - Configure web server to serve static files
   - Use CDN for better performance

4. **Security**
   - Enable HTTPS
   - Configure CSRF settings
   - Set up proper backup procedures

## Support

For issues and questions:
1. Check the troubleshooting section
2. Review Django documentation
3. Check Jazzmin documentation for admin customization

## License

This project is for educational purposes. Please ensure compliance with your institution's policies.
# collegeportal
