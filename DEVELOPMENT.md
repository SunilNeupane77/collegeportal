# Development Guide

## Project Architecture

### Django Apps Structure
```
myproject/                 # Main project configuration
├── settings.py            # Django settings with Jazzmin config
├── urls.py               # Main URL routing
├── views.py              # Main project views
└── templates/            # Base templates

users/                    # User management
├── models.py            # CustomUser model
├── views.py             # Authentication views
├── forms.py             # User forms
└── admin.py             # User admin configuration

campus/                   # Core campus operations
├── models.py            # StudentProfile, TeacherProfile, etc.
├── views.py             # Campus management views
├── forms.py             # Campus forms
└── admin.py             # Campus admin configuration

attendance/               # Attendance tracking
├── models.py            # StudentAttendance, TeacherAttendance
├── views.py             # Attendance views
└── admin.py             # Attendance admin

courses/                  # Course management
├── models.py            # Course, Testimonial models
├── views.py             # Course views
└── admin.py             # Course admin

events/                   # Event management
├── models.py            # Event model
└── admin.py             # Event admin

notifications/            # Notification system
├── models.py            # Notification model
└── admin.py             # Notification admin
```

## Key Models

### CustomUser (users/models.py)
- Extends Django's AbstractUser
- Fields: username, email, phone_number, user_type, is_approved
- User types: ADMIN, TEACHER, STUDENT

### StudentProfile (campus/models.py)
- Links to CustomUser
- Fields: student_id, semester, section, current_subjects
- Relationships: Many-to-many with courses

### TeacherProfile (campus/models.py)
- Links to CustomUser
- Fields: teacher_id, department, subjects_taught

### Attendance Models
- StudentAttendance: Links student to date and present status
- TeacherAttendance: Links teacher to date and present status

## Development Workflow

### Setting Up Development Environment
```bash
# Clone repository
git clone <repository-url>
cd college-information-portal-main

# Setup virtual environment
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# or
venv\Scripts\activate     # Windows

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Start development server
python manage.py runserver 8080
```

### Making Changes

#### Adding New Models
1. Define model in appropriate app's `models.py`
2. Create and run migrations:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```
3. Register in `admin.py` for Jazzmin interface
4. Add to Jazzmin icons in `settings.py`

#### Adding New Views
1. Create view function in `views.py`
2. Add URL pattern in `urls.py`
3. Create template in `templates/` directory
4. Add navigation links if needed

#### Customizing Jazzmin Admin
Edit `JAZZMIN_SETTINGS` in `settings.py`:
- Add new model icons
- Modify navigation structure
- Update branding elements

### Database Management

#### Creating Migrations
```bash
# Create migrations for specific app
python manage.py makemigrations users

# Create migrations for all apps
python manage.py makemigrations

# Show migration status
python manage.py showmigrations
```

#### Applying Migrations
```bash
# Apply all migrations
python manage.py migrate

# Apply specific migration
python manage.py migrate users 0001
```

#### Database Reset (Development Only)
```bash
# Delete database
rm db.sqlite3

# Delete migration files (keep __init__.py)
find . -path "*/migrations/*.py" -not -name "__init__.py" -delete
find . -path "*/migrations/*.pyc" -delete

# Create new migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser
```

### Testing

#### Running Tests
```bash
# Run all tests
python manage.py test

# Run tests for specific app
python manage.py test users

# Run with verbose output
python manage.py test --verbosity=2
```

#### Creating Tests
Create test files in each app:
```python
# users/tests.py
from django.test import TestCase
from django.contrib.auth import get_user_model

class UserModelTest(TestCase):
    def test_create_user(self):
        User = get_user_model()
        user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.assertEqual(user.username, 'testuser')
        self.assertTrue(user.is_active)
```

### Static Files and Media

#### Static Files
- CSS, JS, images stored in `static/` directories
- Collected to `staticfiles/` for production
- Configure in `settings.py`:
  ```python
  STATIC_URL = '/static/'
  STATIC_ROOT = BASE_DIR / 'staticfiles'
  ```

#### Media Files
- User uploads stored in `media/` directory
- Configure in `settings.py`:
  ```python
  MEDIA_URL = '/media/'
  MEDIA_ROOT = BASE_DIR / 'media'
  ```

### Code Style and Best Practices

#### Python Code Style
- Follow PEP 8 guidelines
- Use meaningful variable names
- Add docstrings to functions and classes
- Keep functions small and focused

#### Django Best Practices
- Use Django's built-in authentication
- Validate data in forms and models
- Use Django's ORM instead of raw SQL
- Handle exceptions properly
- Use Django's security features

#### Template Best Practices
- Extend base templates
- Use template inheritance
- Escape user input
- Use Django's built-in template tags

### Debugging

#### Debug Mode
Set `DEBUG = True` in `settings.py` for development

#### Django Debug Toolbar
Add to development environment:
```bash
pip install django-debug-toolbar
```

#### Logging
Configure logging in `settings.py`:
```python
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'file': {
            'level': 'DEBUG',
            'class': 'logging.FileHandler',
            'filename': 'debug.log',
        },
    },
    'loggers': {
        'django': {
            'handlers': ['file'],
            'level': 'DEBUG',
            'propagate': True,
        },
    },
}
```

### Deployment Preparation

#### Production Settings
- Set `DEBUG = False`
- Configure `ALLOWED_HOSTS`
- Use environment variables for secrets
- Configure production database
- Set up static file serving

#### Security Checklist
```bash
# Run Django security check
python manage.py check --deploy
```

### Contributing

#### Git Workflow
1. Create feature branch: `git checkout -b feature-name`
2. Make changes and commit: `git commit -m "Description"`
3. Push branch: `git push origin feature-name`
4. Create pull request

#### Code Review
- Test all changes thoroughly
- Check for security issues
- Ensure code follows project standards
- Update documentation if needed
