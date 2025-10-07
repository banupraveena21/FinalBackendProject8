from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from .models import Attendance, Marks, Course
from django.contrib.auth.models import User

class LoginForm(AuthenticationForm):
    pass

class AttendanceForm(forms.ModelForm):
    class Meta:
        model = Attendance
        fields = ['student', 'course', 'date', 'present']

class MarksForm(forms.ModelForm):
    class Meta:
        model = Marks
        fields = ['student', 'exam', 'marks_obtained']


class UserRegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    first_name = forms.CharField(max_length=30, required=True)
    last_name = forms.CharField(max_length=30, required=True)

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password1', 'password2']




