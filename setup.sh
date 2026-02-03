#!/bin/bash

# College Information Portal Setup Script
echo "=========================================="
echo "College Information Portal Setup"
echo "=========================================="

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null; then
    echo "Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

echo "Python 3 found: $(python3 --version)"

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    if [ $? -eq 0 ]; then
        echo "Virtual environment created successfully"
    else
        echo "Failed to create virtual environment"
        exit 1
    fi
else
    echo "Virtual environment already exists"
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo "Upgrading pip..."
pip install --upgrade pip

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt
if [ $? -eq 0 ]; then
    echo "Dependencies installed successfully"
else
    echo "Failed to install dependencies"
    exit 1
fi

# Run migrations
echo "Running database migrations..."
python manage.py migrate
if [ $? -eq 0 ]; then
    echo "Database migrations completed"
else
    echo "Database migration failed"
    exit 1
fi

# Collect static files
echo "Collecting static files..."
python manage.py collectstatic --noinput
if [ $? -eq 0 ]; then
    echo "Static files collected"
else
    echo "Failed to collect static files"
    exit 1
fi

# Check if superuser exists
echo "Checking for superuser..."
python manage.py shell -c "from django.contrib.auth import get_user_model; User = get_user_model(); print('Superuser exists' if User.objects.filter(is_superuser=True).exists() else 'No superuser found')"

echo ""
echo "=========================================="
echo "Setup completed successfully!"
echo "=========================================="
echo ""
echo "Next Steps:"
echo "1. Create a superuser (admin account):"
echo "   source venv/bin/activate"
echo "   python manage.py createsuperuser"
echo ""
echo "   OR create sample data with test users:"
echo "   source venv/bin/activate"
echo "   python create_sample_data.py"
echo ""
echo "2. Start the development server:"
echo "   source venv/bin/activate"
echo "   python manage.py runserver 8080"
echo ""
echo "3. Access the application:"
echo "   Main Website: http://127.0.0.1:8080/"
echo "   Admin Panel: http://127.0.0.1:8080/admin/"
echo "   Login Selection: http://127.0.0.1:8080/users/login-selection/"
echo ""
echo "For more information, see README.md or QUICKSTART.md"
echo "=========================================="
