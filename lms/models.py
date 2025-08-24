from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings
from django.urls import reverse

class User(AbstractUser):
    class Roles(models.TextChoices):
        INSTRUCTOR = 'instructor', 'Instructor'
        STUDENT = 'student', 'Student'
    role = models.CharField(max_length=20, choices=Roles.choices, default=Roles.STUDENT)

    def is_instructor(self):
        return self.role == self.Roles.INSTRUCTOR

    def is_student(self):
        return self.role == self.Roles.STUDENT

class Course(models.Model):
    CATEGORY_CHOICES = [
        ('dev', 'Development'),
        ('design', 'Design'),
        ('biz', 'Business'),
        ('lang', 'Language'),
    ]
    instructor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='courses')
    title = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=8, decimal_places=2)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='dev')
    image = models.ImageField(upload_to='course_images/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('course_detail', args=[self.pk])

class Lesson(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='lessons')
    title = models.CharField(max_length=200)
    video_link = models.URLField()
    pdf = models.FileField(upload_to='lesson_pdfs/', blank=True, null=True)
    position = models.PositiveIntegerField(default=1)

    class Meta:
        ordering = ['position']

    def __str__(self):
        return f"{self.course.title} – {self.title}"

class Enrollment(models.Model):
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='enrollments')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='enrollments')
    progress = models.PositiveIntegerField(default=0, help_text='0–100')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('student', 'course')

    def __str__(self):
        return f"{self.student.username} → {self.course.title} ({self.progress}%)"
