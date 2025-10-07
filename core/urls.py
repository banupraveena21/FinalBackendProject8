from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('', views.dashboard, name='dashboard'),

    path('students/', views.student_list, name='student_list'),
    path('teachers/', views.teacher_list, name='teacher_list'),
    path('courses/', views.course_list, name='course_list'),
    path('exams/', views.exam_list, name='exam_list'),

    path('attendance/', views.attendance_entry, name='attendance_entry'),
    path('marks/', views.marks_entry, name='marks_entry'),

    path('parent/', views.parent_home, name='parent_home'),
]
