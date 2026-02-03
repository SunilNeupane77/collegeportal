from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Attendance, StudentProfile
from django.core.mail import send_mail
from django.conf import settings


@receiver(post_save, sender=Attendance)
def update_attendance(sender, instance, created, **kwargs):
    if created:
        student = instance.student
        profile, _ = StudentProfile.objects.get_or_create(user=student)
        profile.attended_days += 1 if instance.present else 0
        profile.save()
        
        if profile.total_days > 0 and (profile.attended_days / profile.total_days * 100 < 80):
            # Send email notification
            try:
                send_mail(
                    'Low Attendance Alert',
                    f'Your attendance is below 80%. Contact your faculty.',
                    settings.EMAIL_HOST_USER,
                    [student.email],
                    fail_silently=True,
                )
            except Exception:
                pass

from django.contrib.auth import get_user_model
User = get_user_model()

@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        if instance.user_type == 'STUDENT':
            StudentProfile.objects.get_or_create(user=instance)
        elif instance.user_type == 'TEACHER':
            from .models import TeacherProfile
            TeacherProfile.objects.get_or_create(user=instance)

@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    if instance.user_type == 'STUDENT':
        if hasattr(instance, 'studentprofile'):
             instance.studentprofile.save()
    elif instance.user_type == 'TEACHER':
        if hasattr(instance, 'teacherprofile'):
             instance.teacherprofile.save()