from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.utils import timezone
from datetime import date
from django.shortcuts import redirect, render
from queuing.models import appointments
DOCTOR_ROLE = "doctor"
RECEPTION_ROLE = "receptionist"


def _role_required(user, allowed_roles):
    return user.is_authenticated and user.role in allowed_roles

def redir(request):
    return redirect("login")


@login_required(login_url="login")
def doc_view(request):
    if not _role_required(request.user, [DOCTOR_ROLE]):
        raise PermissionDenied
    
    today = date(2026, 6, 25)
    appointmentsToday=appointments.objects.filter(appointment_date=today)
    context = {
        "page_title": "Doctor Dashboard",
        "role_label": "Doctor",
        "welcome_name": request.user.get_full_name() or request.user.username,
        "pending_patients": 8,
        "completed_consults": 23,
        "follow_ups": 5,
        "next_slot": "10:30 AM",
        "queue_items": appointmentsToday
    }
    return render(request, "mainapp/doc_view.html", context)


@login_required(login_url="login")
def reception(request):
    if not _role_required(request.user, [RECEPTION_ROLE]):
        raise PermissionDenied

    today = timezone.now().date()
    appointmentsToday=appointments.objects.filter(appointment_date=today)
    context = {
        "page_title": "Reception Desk",
        "role_label": "Receptionist",
        "welcome_name": request.user.get_full_name() or request.user.username,
        "waiting_checkins": 12,
        "booked_today": 18,
        "calls_to_make": 4,
        "next_slot": "11:00 AM",
        "queue_items": appointmentsToday
    }
    return render(request, "mainapp/reception.html", context)
