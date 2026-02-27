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

    if len(username) < 3:
      messages.error(request, 'Username must be at least 3 characters long.')
      return redirect('register')
    
    if len(password) < 6:
      messages.error(request, 'Password must be at least 6 characters long.')
      return redirect('register')
    
    if password != confirm_password:
      messages.error(request, 'Passwords do not match.')
      return redirect('register')
    
    if User.objects.filter(username=username).exists():
      messages.error(request, 'Username already taken.')
      return redirect('register') 
    
    if User.objects.filter(email=email).exists():
      messages.error(request, 'Email already registered.')
      return redirect('register')
    
    User.objects.create_user(username=username, email=email, password=password)
    messages.success(request, 'Account created successfully. Please log in.')
    return redirect('login')
  else:
    return render(request, 'register.html')

def login(request):
  return render(request, 'login.html')

def logout(request, username): 
  return redirect('home') # redirect to home page after logout. This should be the proper way for user url routing.

def dashboard(request, username):
  return render(request, 'dashboard.html')

def start_chat(request, username):
  context = {
    'username': username.capitalize(),
  }
  return render(request, 'start-chat.html', context)

def check_chat(request, username):
  room_name = request.POST.get('room_name')
  username = request.POST.get('username')

  # check if the room exists
  if Room.objects.filter(room_name=room_name).exists():
    return redirect(f'/chat/{username}/?chat-name={room_name}') # redirect to the room if it exists and include the logged username in the url. This should be the proper way for user url routing.
  else:
    Room.objects.create(room_name=room_name) # create the room if it doesn't exist
    return redirect(f'/chat/{username}/?chat-name={room_name}') # redirect to the room that was just created and include the logged username in the url. This should be the proper way for user url routing.
    
def chat(request, username):
  room_name = request.GET.get('chat-name') # get the room name from the url
  context = {
    'username': username.capitalize(),
    'room_name': room_name,
  }
  return render(request, 'room.html', context)