from django.contrib import messages
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth import get_user_model
from django.core.exceptions import PermissionDenied
from django.db import transaction
from django.shortcuts import redirect, render
from django.contrib.auth.decorators import login_required

from .models import Clinic

User = get_user_model()

DOCTOR_GROUP = "Doctor"
RECEPTION_GROUP = "receptionist"


def _home_for_user(user):
    if user.role == "doctor":
        return "doc_view"
    if user.role == "receptionist":
        return "reception"


def login(request):
    if request.method == "POST":
        email = request.POST.get("email", "").strip().lower()
        password = request.POST.get("password", "")
        user = authenticate(request, username=email, password=password)

        if user is not None:
            auth_login(request, user)
            home = _home_for_user(user)
            if home is not None:
                return redirect(home)
            return redirect("reception")

        return render(
            request,
            "users/login.html",
            {"error": "Invalid email or password."},
        )

    return render(request, "users/login.html")


def logout(request):
    if request.method == "POST":
        auth_logout(request)
        return redirect("login")

    return redirect("login")


@login_required(login_url="login")
def createReceptionist(request):
    if request.user.role != "doctor":
        raise PermissionDenied

    form_error = None
    show_form = request.method == "POST"

    if request.method == "POST":
        first_name = request.POST.get("first_name", "").strip()
        last_name = request.POST.get("last_name", "").strip()
        email = request.POST.get("email", "").strip().lower()
        password = request.POST.get("password", "")
        confirm_password = request.POST.get("confirm_password", "")

        if not request.user.clinic:
            form_error = "Your account is not linked to a clinic."
        elif not all([first_name, last_name, email, password, confirm_password]):
            form_error = "Please fill in all required fields."
        elif password != confirm_password:
            form_error = "Passwords do not match."
        elif len(password) < 8:
            form_error = "Password must be at least 8 characters."
        elif User.objects.filter(username=email).exists():
            form_error = "A user with this email already exists."

        if form_error is None:
            User.objects.create_user(
                username=email,
                email=email,
                password=password,
                first_name=first_name,
                last_name=last_name,
                role="receptionist",
                clinic=request.user.clinic,
            )
            messages.success(request, "Receptionist account created successfully.")
            return redirect("manage_users")

    return render(
        request,
        "users/user_creation.html",
        {
            "page_title": "Add Users",
            "show_form": show_form,
            "form_error": form_error,
        },
    )

@login_required(login_url="login")
def manageUsers(request):
    users = User.objects.filter(clinic=request.user.clinic)
    return render(request,"users/manage_users.html",{"page_title":"manage users", "users": users})

def register(request):
    if request.method == "POST":
        first_name = request.POST.get("first_name", "").strip()
        last_name = request.POST.get("last_name", "").strip()
        email = request.POST.get("email", "").strip().lower()
        clinic_name = request.POST.get("clinic_name", "").strip()
        password = request.POST.get("password", "")
        if not all([first_name, last_name, email, clinic_name, password]):
            return render(
                request,
                "users/register.html",
                {"error": "Please fill in all required fields."},
            )

        if User.objects.filter(username=email).exists():
            return render(
                request,
                "users/register.html",
                {"error": "A user with this email already exists."},
            )

        if Clinic.objects.filter(name__iexact=clinic_name).exists():
            return render(
                request,
                "users/register.html",
                {"error": "A clinic with this name already exists."},
            )

        with transaction.atomic():
            clinic = Clinic.objects.create(name=clinic_name)
            User.objects.create_user(
                username=email,
                email=email,
                password=password,
                first_name=first_name,
                last_name=last_name,
                role="doctor",
                clinic=clinic,
            )
        messages.success(request, "Account created successfully. You can log in now.")
        return redirect("login")

    return render(request, "users/register.html")
