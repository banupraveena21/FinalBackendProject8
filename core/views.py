from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .forms import LoginForm, AttendanceForm, MarksForm, UserRegisterForm
from .models import Student, Teacher, Course, Exam, Attendance, Marks
from django.contrib import messages


def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Registration successful. You can now log in.")
            return redirect('login')  # redirect to login page
    else:
        form = UserRegisterForm()
    return render(request, 'core/register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('dashboard')
    else:
        form = LoginForm()
    return render(request, 'core/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def dashboard(request):
    # show summary counts
    num_students = Student.objects.count()
    num_teachers = Teacher.objects.count()
    num_courses = Course.objects.count()
    num_exams = Exam.objects.count()
    context = {
        'num_students': num_students,
        'num_teachers': num_teachers,
        'num_courses': num_courses,
        'num_exams': num_exams,
    }
    return render(request, 'core/dashboard.html', context)

@login_required
def student_list(request):
    students = Student.objects.all()
    return render(request, 'core/student_list.html', {'students': students})

@login_required
def teacher_list(request):
    teachers = Teacher.objects.all()
    return render(request, 'core/teacher_list.html', {'teachers': teachers})

@login_required
def course_list(request):
    courses = Course.objects.all()
    return render(request, 'core/course_list.html', {'courses': courses})

@login_required
def exam_list(request):
    exams = Exam.objects.all()
    return render(request, 'core/exam_list.html', {'exams': exams})

@login_required
def attendance_entry(request):
    if request.method == 'POST':
        form = AttendanceForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('attendance_entry')
    else:
        form = AttendanceForm()
    records = Attendance.objects.all()
    return render(request, 'core/attendance.html', {'form': form, 'records': records})

@login_required
def marks_entry(request):
    if request.method == 'POST':
        form = MarksForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('marks_entry')
    else:
        form = MarksForm()
    marks = Marks.objects.all()
    return render(request, 'core/marks_entry.html', {'form': form, 'marks': marks})

@login_required
def parent_home(request):
    # Assume user is linked to a Student
    student = Student.objects.filter(user=request.user).first()
    if not student:
        return redirect('dashboard')
    # fetch exams, marks, attendance
    total_attendance = Attendance.objects.filter(student=student).count()
    present_count = Attendance.objects.filter(student=student, present=True).count()
    marks = Marks.objects.filter(student=student)
    return render(request, 'core/parent_home.html', {
        'student': student,
        'total_attendance': total_attendance,
        'present_count': present_count,
        'marks': marks,
    })
