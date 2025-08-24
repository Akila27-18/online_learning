from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Enrollment
from .emails import send_enrollment_welcome

@receiver(post_save, sender=Enrollment)
def on_enrollment_created(sender, instance, created, **kwargs):
    if created:
        send_enrollment_welcome(
            to_email=instance.student.email or '',
            course_title=instance.course.title,
            student_name=instance.student.username,
        )
