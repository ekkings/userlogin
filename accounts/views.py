from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages

def home(request):
    if request.user.is_authenticated:
        return render(request, 'accounts/home.html', {'username': request.user.username})
    else:
        return redirect('login')


def register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if len(password)<8:
            messages.error(request, 'Password must be at least 8 characters long!')
            return redirect('register')

        if password != confirm_password:
            messages.error(request, 'Passwords do not match!')
            return redirect('register')
        
        if password.isdigit():
            messages.error(request, 'Password cannot be entirely numeric!')
            return redirect('register')
        
        if password.isalpha():
            messages.error(request, 'Password must contain at least one numeric character!')
            return redirect('register')
        
        if password.lower() == username.lower():
            messages.error(request, 'Password cannot be too similar to the username!')
            return redirect('register')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists!')
            return redirect('register')

        if password == confirm_password:
            user = User.objects.create_user(username=username, password=password)
            user.save()
            messages.success(request, 'Registration successful! Please log in.')
            return redirect('login')
    return render(request, 'accounts/register.html')


def user_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, 'Invalid username or password!')
            return redirect('login')
    return render(request, 'accounts/login.html')


def user_logout(request):
    logout(request)
    return redirect('login')