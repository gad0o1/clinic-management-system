from django.shortcuts import get_object_or_404, render
from django.contrib.auth.decorators import login_required
from .models import patient


@login_required
def getall(request):
    patients = patient.objects.filter(clinic=request.user.clinic)
    return render(
        request,
        'patients/all_patients.html',
        {
            'page_title': 'All Patients',
            'patients': patients,
        },
    )

@login_required
def patient_detail(request, pk):
    patient_obj = get_object_or_404(patient, pk=pk)
    return render(
        request,
        'patients/patient_detail.html',
        {
            'page_title': f'Patient Detail - {patient_obj.full_name}',
            'patient': patient_obj,
        },
    )

@login_required
def patientDataReception(request):
    patients = patient.objects.filter(clinic=request.user.clinic)
    return render(
        request,
        'patients/patientDataReception.html',
        {
            'page_title': 'Patient Data Reception',
            'patients': patients,
        },
    )