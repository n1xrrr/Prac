from django.shortcuts import render, redirect
from django.contrib.auth import login
from .forms import UserRegistrationForm, UserLoginForm


def register_view(request):
    form = UserRegistrationForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        return redirect("home")

    return render(request, "register.html", {"form": form})

def login_view(request):
    form = UserLoginForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        login(request, form.get_user())
        return redirect("home")

    return render(request, "login.html", {"form": form})

def index(request):
    register_form = UserRegistrationForm()
    login_form = UserLoginForm()

    if request.method == "POST":

        # регистрация
        if "register_submit" in request.POST:
            register_form = UserRegistrationForm(request.POST)
            if register_form.is_valid():
                user = register_form.save()
                login(request, user)
                return redirect("index")

        # вход
        elif "login_submit" in request.POST:
            login_form = UserLoginForm(request.POST)
            if login_form.is_valid():
                login(request, login_form.get_user())
                return redirect("index")

    return render(request, "index.html", {
        "register_form": register_form,
        "login_form": login_form,
    })

