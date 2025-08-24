from django.test import TestCase
from django.urls import reverse
from django.core.files.uploadedfile import SimpleUploadedFile
from django.contrib.auth import get_user_model
from .models import Course, Lesson, Enrollment

class LmsSmokeTests(TestCase):
    def setUp(self):
        User = get_user_model()
        self.instructor = User.objects.create_user(username='inst', password='pass', role='instructor')
        self.student = User.objects.create_user(username='stud', password='pass', role='student')
        self.course = Course.objects.create(instructor=self.instructor, title='T', description='D', price='10.00', category='dev')
        self.lesson = Lesson.objects.create(course=self.course, title='L1', video_link='https://example.com', position=1)

    def test_course_list(self):
        resp = self.client.get(reverse('course_list'))
        self.assertEqual(resp.status_code, 200)

    def test_enroll_permission(self):
        self.client.login(username='stud', password='pass')
        self.client.get(reverse('enroll', args=[self.course.pk]))
        self.assertTrue(Enrollment.objects.filter(student=self.student, course=self.course).exists())
