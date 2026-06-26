from django.shortcuts import render,redirect
from django.contrib.auth.decorators import login_required
from .models import appointments
from patients.models import patient

@login_required
def queueCrud(request):
    return render(request,"queuing/editQueue.html")

@login_required
def registerAppointment(request):
    if request.method=="POST":
        name = request.POST.get('first_name') + " " + request.POST.get('last_name')
        phone = request.POST.get('phone_number')
        gender = request.POST.get('gender')
        dob = request.POST.get('dob')
        appointment_date = request.POST.get('doa')

        existing_patient = patient.objects.filter(clinic=request.user.clinic,phone_number=phone).first()
        if existing_patient:
            patient_obj = existing_patient
        else:
            patient_obj = patient.objects.create(
                clinic=request.user.clinic,
                full_name=name,
                phone_number=phone,
                gender=gender,
                date_of_birth=dob
            )
        appointments.objects.create(
        patient=patient_obj,
        appointment_date=appointment_date,
        status ='Scheduled',
        )

    return render(request,"queuing/registerAppointment.html",{'page_title':'Register Appointment'})

@login_required
def finish_consultation(request, appointment_id):
    if request.method == 'POST':
        appointment = appointments.objects.get(id=appointment_id)
        appointment.status = 'Completed'
        appointment.save()
        return redirect("doc_view")
    