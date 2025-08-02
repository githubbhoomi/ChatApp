# from django.shortcuts import render
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required
# def index(request):
    
#     if request.method == "POST":
#         room_name = request.POST.get("room_name")
#         # Do something like redirect or render
#         return render(request, 'room.html', {'room_name': room_name})
#     return render(request, 'index.html')


@login_required
def index(request):
    return render(request, "index.html")
@login_required
def room(request, room_name):
    return render(request, "room.html", {
        "room_name": room_name
    })




def register_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists')
            return redirect('register')
        user = User.objects.create_user(username=username, password=password)
        login(request, user)
        return redirect('/')  # redirect to chat page or home
    return render(request, 'register.html')

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('/index')  # redirect to chat page or home
        else:
            messages.error(request, 'Invalid credentials')
            return redirect('index')
    return render(request, 'login.html')

def logout_view(request):
    logout(request)
    return redirect('login')
