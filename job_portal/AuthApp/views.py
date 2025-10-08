from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import HttpResponseServerError


def login_view(request):
    try:
        if request.method == 'POST':
            u = request.POST.get('username', '')
            pas = request.POST.get('password', '')

            if not u or not pas:
                messages.error(request, "Username and Password are required.")
                return redirect('/auth/login')

            user = authenticate(request, username=u, password=pas)
            if user is not None:
                login(request, user)
                messages.success(request, "Login Successfully..!")
                return redirect('/')
            else:
                messages.error(request, "Invalid Username or Password..!")
                return redirect('/auth/login')

        template = 'Auth/login.html'
        return render(request, template, {})

    except Exception as e:
        messages.error(request, f"An error occurred in: {str(e)}")
        return redirect('/auth/login')


def register_view(request):
    try:
        if request.method == 'POST':
            form = UserCreationForm(request.POST)
            if form.is_valid():
                form.save()
                messages.success(request, "Registration Successfully..!")
                return redirect('/')
            else:
                messages.error(request, "Enter valid registration details.")
                return redirect('/auth/register')

        form = UserCreationForm()
        template = 'Auth/register.html'
        context = {'form': form}
        return render(request, template, context)

    except:
        messages.error(request, f"An error occurred in registration")
        return redirect('/auth/register')


def logout_view(request):
    try:
        logout(request)
        messages.success(request, "Logout successfully...!")
        return redirect('/')
    except Exception as e:
        messages.error(request, f"An error occurred in logout: {str(e)}")
        return redirect('/')
