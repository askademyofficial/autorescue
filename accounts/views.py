from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout

from .forms import UserRegistrationForm


def register_view(request):
    if request.method == "POST":
        form = UserRegistrationForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, "You have successfully created an account.")
            return redirect('login')

    context = {
        "form": UserRegistrationForm()
    }

    return render(request,'accounts/register.html', context)



def login_view(request):
    error_msg = None

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect("dashboard")

        error_msg = "Invalid username or password"

    return render(request, "accounts/login.html", {"error_msg": error_msg})


def logout_view(request):
    logout(request)
    messages.success(request,"You have been logged out successfully.")
    return redirect('login')