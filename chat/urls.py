from django.urls import path
from . import views

urlpatterns = [
  path('home/', views.home, name='home'),
  path('register/', views.register, name='register'),
  path('login/', views.login, name='login'),
  path('logout/<str:username>/', views.logout, name='logout'),
  path('dashboard/<str:username>/', views.dashboard, name='dashboard'),
  path('start-chat/<str:username>', views.start_chat, name='start_chat'),
  path('check-chat/<str:username>/', views.check_chat, name='check_chat'),
  path('chat/<str:username>/', views.chat, name='chat'),
]