from django.shortcuts import render, redirect
from django.http import HttpResponse

from users.models import Appointment
from .forms import AppointmentForm  
from users.models import Appointment, DoctorProfile, PatientProfile




def home(request):
    return render(request, 'home.html')


def patient_register(request):
    if request.method == "POST":
        
        name = request.POST.get('name')
        email = request.POST.get('email')

        
        return redirect('expert_doctors')

    
    return render(request, 'hospital/patient_register.html')


def expert_doctors(request):
    
    doctors_by_department = {
        "Cardiology": [
            {
                "name": "Dr. A. Kumar",
                "qualification": "MD, DM (Cardiology)",
                "experience": "12 years experience",
                "image": "doctors/doctor1.jpg"
            },
            {
                "name": "Dr. Priya Nair",
                "qualification": "MBBS, MD (Cardiology)",
                "experience": "8 years experience",
                "image": "doctors/doctor2.jpg"
            },
        ],
        "Neurology": [
            {
                "name": "Dr. Rohan Das",
                "qualification": "MD, DM (Neurology)",
                "experience": "10 years experience",
                "image": "doctors/doctor3.jpg"
            },
        ],
        "Orthopedics": [
            {
                "name": "Dr. Meena Patel",
                "qualification": "MBBS, MS (Orthopedics)",
                "experience": "15 years experience",
                "image": "doctors/doctor4.jpg"
            },
        ],
    }


    return render(request, 'hospital/expert_doctors.html', {
        'doctors_by_department': doctors_by_department
    })



def create_appointment(request):
    if request.method == "POST":
        form = AppointmentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('appointment_list')  
    else:
        form = AppointmentForm()
    return render(request, 'hospital/appointment_form.html', {'form': form})

def appointment_form(request):
    doctor = request.GET.get("doctor") 
    return render(request, "appointment_form.html", {"doctor": doctor})
