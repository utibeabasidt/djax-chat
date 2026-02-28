from django.shortcuts import render, redirect
from chat.models import Room, Message
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout

# Create your views here.
def home(request):
  return render(request, 'home.html')

def register(request):
  if request.method == 'POST':
    username = request.POST.get('username')
    email = request.POST.get('email')
    password = request.POST.get('password')
    confirm_password = request.POST.get('confirm_password')

    context = {
      'username': username,
      'email': email,
    }

    if len(username) < 3:
      messages.error(request, 'Username must be at least 3 characters long.')
      return render(request, 'register.html', context)
    
    if len(password) < 6:
      messages.error(request, 'Password must be at least 6 characters long.')
      return render(request, 'register.html', context)
    
    if password != confirm_password:
      messages.error(request, 'Passwords do not match.')
      return render(request, 'register.html', context)
    
    if User.objects.filter(username=username).exists():
      messages.error(request, 'Username already taken.')
      return render(request, 'register.html', context) 
    
    if User.objects.filter(email=email).exists():
      messages.error(request, 'Email already registered.')
      return render(request, 'register.html', context)
    
    User.objects.create_user(username=username, email=email, password=password)
    messages.success(request, 'Account created successfully. Please log in.')
    return redirect('login')
  else:
    return render(request, 'register.html')

def login(request):
  if request.method == 'POST':
    username = request.POST.get('username')
    password = request.POST.get('password')

    user = authenticate(request, username=username, password=password)

    if user is not None:
      auth_login(request, user)
      messages.success(request, 'login successful.')
      return redirect(f'/dashboard/{username}/') # redirect to the dashboard after successful login. This should be the proper way for user url routing.
    else:
      messages.error(request, 'Invalid username or password.')
      return redirect('login')
  else:
    return render(request, 'login.html')

def logout(request, username): 
  auth_logout(request)
  messages.success(request, 'Logout successful.')
  return redirect('home') # redirect to home page after logout. This should be the proper way for user url routing.

def dashboard(request, username):
  return render(request, 'dashboard.html')

def create_room(request, username):
  context = {
    'username': username.capitalize(),
  }
  return render(request, 'create-room.html', context)


    
def room(request, username):
  room_name = request.GET.get('chat-name') # get the room name from the url
  context = {
    'username': username.capitalize(),
    'room_name': room_name,
  }
  return render(request, 'room.html', context)

def join_room(request, username):
  context = {
    'username': username.capitalize(),
  }
  return render(request, 'join-room.html', context)