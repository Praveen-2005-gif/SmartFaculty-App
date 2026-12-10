from django.urls import path
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import PasswordChangeDoneView, PasswordChangeView

from . import views


urlpatterns = [
    path('', views.portal_home, name='portal_home'),
    path('login/', views.login_view, name='login'),
    path('student/login/', views.student_login, name='student_login'),
    path('register/', views.register_student, name='register_student'),
    path('faculty/login/', views.faculty_login, name='faculty_login'),
    path('faculty/register/', views.register_faculty, name='register_faculty'),
    path('logout/', views.logout_view, name='logout'),
    path('student/', views.student_dashboard, name='student_dashboard'),
    path('faculty/', views.faculty_dashboard, name='faculty_dashboard'),
    path('faculty/profile/', views.faculty_profile, name='faculty_profile'),
    path('admin-portal/login/', views.admin_portal_login, name='admin_portal_login'),
    path('admin-portal/', views.admin_dashboard, name='admin_dashboard'),
    path(
        'account/password/change/',
        login_required(PasswordChangeView.as_view(
            template_name='password_change.html',
            success_url='/account/password/change/done/',
        )),
        name='password_change',
    ),
    path(
        'account/password/change/done/',
        login_required(PasswordChangeDoneView.as_view(template_name='password_change_done.html')),
        name='password_change_done',
    ),
]
