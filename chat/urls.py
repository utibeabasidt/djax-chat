from django.urls import path
from . import views

urlpatterns = [
  path('home/', views.home, name='home'),
  path('register/', views.register, name='register'),
  path('login/', views.login, name='login'),
  path('logout/<str:username>/', views.logout, name='logout'),
  path('dashboard/<str:username>/', views.dashboard, name='dashboard'),
  path('create_room/<str:username>/', views.create_room, name='create_room'),
  path('join_room/<str:username>/', views.join_room, name='join_room'),
  path('room/<str:username>/', views.room, name='room'),
  path('send_message/', views.send_message, name='send_messages'),
  path('get_messages/<str:room_name>/', views.get_messages, name='get_messages'),
]