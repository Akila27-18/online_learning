from django.core.mail import send_mail
from django.conf import settings

def send_enrollment_welcome(to_email, course_title, student_name):
    subject = f"Welcome to {course_title}!"
    message = (
        f"Hi {student_name},\n\n"
        f"You're enrolled in {course_title}. Start learning now!\n\n"
        f"— The LMS Team"
    )
    if to_email:
        send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [to_email])

def send_weekly_progress(to_email, student_name, lines):
    subject = "Your Weekly Progress Report"
    body = [
        f"Hi {student_name},",
        "Here is your course progress:",
        *[f" • {title}: {prog}%" for title, prog in lines],
        "\nKeep going!",
        "— The LMS Team",
    ]
    if to_email:
        send_mail(subject, "\n".join(body), settings.DEFAULT_FROM_EMAIL, [to_email])
