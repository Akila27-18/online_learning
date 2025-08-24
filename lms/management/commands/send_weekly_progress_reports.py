from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from lms.models import Enrollment
from lms.emails import send_weekly_progress

class Command(BaseCommand):
    help = 'Send weekly progress report emails to students.'

    def handle(self, *args, **options):
        User = get_user_model()
        students = User.objects.filter(role='student')
        for s in students:
            enrolls = Enrollment.objects.select_related('course').filter(student=s)
            if not enrolls:
                continue
            lines = [(e.course.title, e.progress) for e in enrolls]
            send_weekly_progress(to_email=s.email or '', student_name=s.username, lines=lines)
        self.stdout.write(self.style.SUCCESS('Weekly progress emails sent.'))
