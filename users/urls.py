"""
为应用程序users定义url模式
"""
from django.urls import path, include
from django.contrib.auth import views as auth_views
from . import views

app_name = 'users'

urlpatterns = [
    path('logout/', auth_views.LogoutView.as_view(next_page='learning_logs:index'), name='logout'),
    # Include default auth urls.
    path('', include('django.contrib.auth.urls')),
    # Registration page.
    path('register/', views.register, name='register'),
    
]