from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User, Course, Enrollment

class SignUpForm(UserCreationForm):
    role = forms.ChoiceField(choices=User.Roles.choices)
    class Meta:
        model = User
        fields = ("username", "email", "role", "password1", "password2")

class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ("title", "description", "price", "category", "image")

class CourseSearchForm(forms.Form):
    q = forms.CharField(label='Search title', required=False)
    category = forms.ChoiceField(choices=[('', 'All Categories')] + list(Course.CATEGORY_CHOICES), required=False)

class ProgressForm(forms.ModelForm):
    class Meta:
        model = Enrollment
        fields = ("progress",)
        widgets = {
            'progress': forms.NumberInput(attrs={'min': 0, 'max': 100})
        }
