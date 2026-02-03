#!/usr/bin/env python
"""
Sample data creation script for College Information Portal
Run this after setting up the project to create test data
"""

import os
import sys
import django
from django.core.management import execute_from_command_line

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')
django.setup()

from django.contrib.auth import get_user_model
from users.models import CustomUser
from campus.models import StudentProfile, TeacherProfile, Course
from courses.models import Course as CourseModel, Testimonial
from events.models import Event
from notifications.models import Notification
from datetime import date, datetime

User = get_user_model()

def create_sample_data():
    print("Creating sample data...")
    
    # Create admin user
    if not User.objects.filter(username='admin').exists():
        admin = User.objects.create_user(
            username='admin',
            email='admin@college.edu',
            password='admin123',
            user_type='ADMIN',
            is_staff=True,
            is_superuser=True,
            is_approved=True
        )
        print("SUCCESS: Admin user created (username: admin, password: admin123)")
    
    # Create teacher users
    teachers_data = [
        {'username': 'teacher1', 'email': 'teacher1@college.edu', 'phone': '1234567890'},
        {'username': 'teacher2', 'email': 'teacher2@college.edu', 'phone': '1234567891'},
    ]
    
    for teacher_data in teachers_data:
        if not User.objects.filter(username=teacher_data['username']).exists():
            teacher = User.objects.create_user(
                username=teacher_data['username'],
                email=teacher_data['email'],
                password='teacher123',
                phone_number=teacher_data['phone'],
                user_type='TEACHER',
                is_approved=True
            )
            
            # Create teacher profile
            TeacherProfile.objects.create(
                user=teacher,
                teacher_id=f"T{teacher.id:03d}",
                department="Computer Science",
                subjects_taught="Programming, Database"
            )
            print(f"SUCCESS: Teacher created: {teacher_data['username']} (password: teacher123)")
    
    # Create student users
    students_data = [
        {'username': 'student1', 'email': 'student1@college.edu', 'phone': '1234567892'},
        {'username': 'student2', 'email': 'student2@college.edu', 'phone': '1234567893'},
        {'username': 'student3', 'email': 'student3@college.edu', 'phone': '1234567894'},
    ]
    
    for student_data in students_data:
        if not User.objects.filter(username=student_data['username']).exists():
            student = User.objects.create_user(
                username=student_data['username'],
                email=student_data['email'],
                password='student123',
                phone_number=student_data['phone'],
                user_type='STUDENT',
                is_approved=True
            )
            
            # Create student profile
            StudentProfile.objects.create(
                user=student,
                student_id=f"S{student.id:03d}",
                semester="1st",
                section="A"
            )
            print(f"SUCCESS: Student created: {student_data['username']} (password: student123)")
    
    # Create sample courses
    courses_data = [
        {'name': 'Computer Programming', 'code': 'CS101', 'credits': 3},
        {'name': 'Database Management', 'code': 'CS201', 'credits': 3},
        {'name': 'Web Development', 'code': 'CS301', 'credits': 4},
    ]
    
    for course_data in courses_data:
        if not CourseModel.objects.filter(code=course_data['code']).exists():
            CourseModel.objects.create(
                name=course_data['name'],
                code=course_data['code'],
                credits=course_data['credits'],
                description=f"Introduction to {course_data['name']}"
            )
            print(f"SUCCESS: Course created: {course_data['name']}")
    
    # Create sample events
    if not Event.objects.filter(title='Welcome Orientation').exists():
        Event.objects.create(
            title='Welcome Orientation',
            description='Welcome orientation for new students',
            date=date.today(),
            location='Main Auditorium'
        )
        print("SUCCESS: Sample event created")
    
    # Create sample notifications
    if not Notification.objects.filter(title='Welcome to College Portal').exists():
        Notification.objects.create(
            title='Welcome to College Portal',
            message='Welcome to the College Information Portal. Please update your profile.',
            recipient='ALL'
        )
        print("SUCCESS: Sample notification created")
    
    print("\n" + "="*50)
    print("Sample data creation completed!")
    print("="*50)
    print("\nTest Login Credentials:")
    print("Admin: username=admin, password=admin123")
    print("Teacher: username=teacher1, password=teacher123")
    print("Student: username=student1, password=student123")
    print("\nAccess the application at: http://127.0.0.1:8080/")
    print("Admin panel at: http://127.0.0.1:8080/admin/")

if __name__ == '__main__':
    create_sample_data()
