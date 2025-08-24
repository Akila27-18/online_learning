from django.urls import path
from .views import (
    signup,
    CourseListView, CourseDetailView, CourseCreateView, CourseUpdateView, CourseDeleteView,
    LessonDetailView,
    enroll, update_progress, my_enrollments,
)

urlpatterns = [
    path('signup/', signup, name='signup'),

    path('', CourseListView.as_view(), name='course_list'),
    path('course/<int:pk>/', CourseDetailView.as_view(), name='course_detail'),
    path('course/add/', CourseCreateView.as_view(), name='course_add'),
    path('course/<int:pk>/edit/', CourseUpdateView.as_view(), name='course_edit'),
    path('course/<int:pk>/delete/', CourseDeleteView.as_view(), name='course_delete'),

    path('lesson/<int:pk>/', LessonDetailView.as_view(), name='lesson_detail'),

    path('course/<int:pk>/enroll/', enroll, name='enroll'),
    path('enrollment/<int:enrollment_id>/progress/', update_progress, name='update_progress'),
    path('me/enrollments/', my_enrollments, name='my_enrollments'),
]
