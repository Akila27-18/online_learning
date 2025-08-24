from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.core.exceptions import PermissionDenied

from .models import Course, Lesson, Enrollment, User
from .forms import SignUpForm, CourseForm, CourseSearchForm, ProgressForm

def signup(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('course_list')
    else:
        form = SignUpForm()
    return render(request, 'registration/signup.html', {'form': form})

class InstructorRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        return self.request.user.is_authenticated and self.request.user.is_instructor()

class OwnCourseMixin(UserPassesTestMixin):
    def test_func(self):
        course = self.get_object()
        return self.request.user.is_authenticated and self.request.user == course.instructor

class CourseListView(ListView):
    model = Course
    template_name = 'lms/course_list.html'
    context_object_name = 'courses'
    paginate_by = 6

    def get_queryset(self):
        qs = Course.objects.select_related('instructor')
        self.search_form = CourseSearchForm(self.request.GET or None)
        if self.search_form.is_valid():
            q = self.search_form.cleaned_data.get('q')
            cat = self.search_form.cleaned_data.get('category')
            if q:
                qs = qs.filter(title__icontains=q)
            if cat:
                qs = qs.filter(category=cat)
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['search_form'] = self.search_form
        return ctx

class CourseDetailView(DetailView):
    model = Course
    template_name = 'lms/course_detail.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        course = self.object
        enrolled = False
        enrollment = None
        if self.request.user.is_authenticated and self.request.user.is_student():
            enrollment = Enrollment.objects.filter(student=self.request.user, course=course).first()
            enrolled = bool(enrollment)
        ctx.update({
            'lessons': course.lessons.all(),
            'enrolled': enrolled,
            'enrollment': enrollment,
            'progress_form': ProgressForm(instance=enrollment) if enrollment else None,
        })
        return ctx

class CourseCreateView(LoginRequiredMixin, InstructorRequiredMixin, CreateView):
    model = Course
    form_class = CourseForm
    template_name = 'lms/course_form.html'

    def form_valid(self, form):
        form.instance.instructor = self.request.user
        return super().form_valid(form)

class CourseUpdateView(LoginRequiredMixin, OwnCourseMixin, UpdateView):
    model = Course
    form_class = CourseForm
    template_name = 'lms/course_form.html'

class CourseDeleteView(LoginRequiredMixin, OwnCourseMixin, DeleteView):
    model = Course
    success_url = reverse_lazy('course_list')
    template_name = 'lms/enrollment_confirm.html'

@login_required
def enroll(request, pk):
    course = get_object_or_404(Course, pk=pk)
    if not request.user.is_student():
        raise PermissionDenied("Only students can enroll.")
    Enrollment.objects.get_or_create(student=request.user, course=course)
    return redirect(course.get_absolute_url())

@login_required
def update_progress(request, enrollment_id):
    enrollment = get_object_or_404(Enrollment, pk=enrollment_id, student=request.user)
    if request.method == 'POST':
        form = ProgressForm(request.POST, instance=enrollment)
        if form.is_valid():
            form.save()
    return redirect(enrollment.course.get_absolute_url())

@login_required
def my_enrollments(request):
    if not request.user.is_student():
        raise PermissionDenied
    enrolls = Enrollment.objects.select_related('course').filter(student=request.user)
    return render(request, 'lms/enrollments.html', {'enrollments': enrolls})

class LessonDetailView(LoginRequiredMixin, DetailView):
    model = Lesson
    template_name = 'lms/lesson_detail.html'

    def dispatch(self, request, *args, **kwargs):
        obj = self.get_object()
        if not request.user.is_authenticated:
            return super().dispatch(request, *args, **kwargs)
        if request.user.is_instructor() and obj.course.instructor == request.user:
            return super().dispatch(request, *args, **kwargs)
        if request.user.is_student():
            enrolled = Enrollment.objects.filter(student=request.user, course=obj.course).exists()
            if enrolled:
                return super().dispatch(request, *args, **kwargs)
        raise PermissionDenied("You must be enrolled to view this lesson.")
