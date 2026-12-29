from django.shortcuts import render, redirect
from django.http import HttpResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .forms import PatientModelForm
from .models import Patient
from .serializers import PatientSerializer
from django.shortcuts import get_object_or_404
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
# Create your views here.
def home(request):
    context = {
        "hospital_name": "Medicore Hospital",
        "total_patients": 120,
    }
    return render(request, 'patients/home.html', context)

def patient_list(request):
    return HttpResponse("Patient List Page")

def register_patient(request):
    if request.method == "POST":
        form = PatientModelForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("patient_success")
    else:
        form = PatientModelForm()
    return render(
        request,
        "patients/register.html",
        {"form": form}
    ) 

def patient_success(request):
    return render(
        request,
        "patients/success.html"
    )

class PatientViewSet(viewsets.ModelViewSet):
    queryset = Patient.objects.all()
    serializer_class = PatientSerializer
    permission_classes = [IsAuthenticated]