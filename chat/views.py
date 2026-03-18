from django.shortcuts import render, redirect, get_object_or_404
from chat.models import Room, Message
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse, JsonResponse

# HOME
def home(request):
  return render(request, 'home.html')

# REGISTER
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
    return redirect('/login/')
  else:
    return render(request, 'register.html')

# LOGIN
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
      return redirect('/login/')
  else:
    return render(request, 'login.html')

# LOGOUT
def logout(request, username): 
  auth_logout(request)
  messages.success(request, 'Logout successful.')
  return redirect('/home/') # redirect to home page after logout. This should be the proper way for user url routing.

# DASHBOARD
@login_required(login_url='login') # automatically redirects to the login page if the user is not logged in
def dashboard(request, username):
  # if the user url is incorrect, refresh the page with the correct url route
  if request.user.username != username:
    username=request.user.username
    return redirect(f'/dashboard/{username}/')  
  return render(request, 'dashboard.html')

# CREATE_ROOM
@login_required(login_url='login')
def create_room(request, username):
  if request.user.username != username:
    username=request.user.username
    return redirect(f'/create_room/{username}/')
  if request.method == 'POST':
    room_name = request.POST.get('room_name')
    room_code = request.POST.get('room_code')
    if Room.objects.filter(room_name=room_name).exists():
      messages.error(request, 'Room name already exists. Please choose a different name.')
      return render(request, 'create-room.html')
    if Room.objects.filter(room_code=room_code).exists():
      messages.error(request, 'Room code already exists. Please choose a different code.')
      return render(request, 'create-room.html')
    
    Room.objects.create(room_name=room_name, room_code=room_code)
    messages.success(request, f'Room "{room_name}" created successfully. You can now join the room.')
    return redirect(f'/room/{username}/?room-name={room_name}') # redirect to room page after creating a room. This should be the proper way for user url routing.
  else:
    return render(request, 'create-room.html')

# JOIN_ROOM
@login_required(login_url='login')
def join_room(request, username):
  if request.user.username != username:
    username = request.user.username
    return redirect(f'/join_room/{username}')
  if request.method == 'POST':
    room_name = request.POST.get('room_name')
    room_code = request.POST.get('room_code')

    try:
      room = Room.objects.get(room_name=room_name)
      if room.room_code == room_code:
        messages.success(request, f'Joined room "{room_name}" successfully.')
        return redirect(f'/room/{username}/?room-name={room_name}') # redirect to room page after joining a room. This should be the proper way for user url routing.
      else:
        messages.error(request, 'Incorrect room code. Please try again.')
        return render(request, 'join-room.html')
    except Room.DoesNotExist:
      messages.error(request, 'Room does not exist. Please check the room name and try again.')
  return render(request, 'join-room.html')
    
# ROOM
@login_required(login_url='login')
def room(request, username):
  # Get the room name from the URL (?room-name=...)
  room_name = request.GET.get('room-name')
  
  # Validation: If room_name is missing entirely from the URL
  if not room_name:
    messages.error(request, "No room name provided.")
    return redirect(f'/dashboard/{request.user.username}/')

  # Security: Ensure user is looking at their own room path
  if request.user.username != username:
    return redirect(f'/room/{request.user.username}/?room-name={room_name}')

  # Check database for existence
  if not Room.objects.filter(room_name=room_name).exists():
    messages.error(request, f'Room "{room_name}" does not exist.')
    return redirect(f'/dashboard/{request.user.username}/')
  
  # If we got here, room_name is a valid string
  room_details = get_object_or_404(Room, room_name=room_name)
  
  context = {
    'username': request.user.username,
    'room': room_details
  }
  return render(request, 'room.html', context)

# SEND TO DB
@login_required(login_url='login')
def send_message(request):
  username = request.POST.get('username')
  room_name = request.POST.get('room_name')
  message = request.POST.get('message')
  Message.objects.create(user=username, room_name=room_name, text=message)

  return HttpResponse('message created ')

# GET FROM DB
def get_messages(request, room_name):
  room_details = Room.objects.get(room_name=room_name) # get this room name
  messages = Message.objects.filter(room_name=room_details.room_name) # filter the messages that belongs to this room name
  data = []
  # looping through each message to add a json about each message to the data 
  for m in messages:
    data.append({
      "user": m.user,  # since it's a CharField
      "text": m.text,
      # Format the date into a readable string
      "date": m.date.strftime("%b %d, %Y %I:%M %p"),  
      # Example: "Mar 18, 2026 12:15 PM"
    })
  return JsonResponse({"messages": data})


