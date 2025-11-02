from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib import messages
from .forms import (
    PatientRegistrationForm,
    DoctorRegistrationForm,
    AdminUserCreationForm
)
from django.contrib.auth.decorators import login_required
from .models import Appointment , PatientProfile,DoctorProfile

def home(request):
    return render(request,'home.html')

def register_patient(request):
    if request.method == 'POST':
        form = PatientRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, "Patient account created successfully!")
            return redirect('login')
    else:
        form = PatientRegistrationForm()
    return render(request, 'users/register_patient.html', {'form': form})



def register_doctor(request):
    if request.method == 'POST':
        form = DoctorRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, "Doctor account created successfully!")
            return redirect('login')
    else:
        form = DoctorRegistrationForm()
    return render(request, 'users/register_doctor.html', {'form': form})



def register_admin(request):
    if request.method == 'POST':
        form = AdminUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.is_admin = True
            user.save()
            messages.success(request, "Admin account created successfully!")
            return redirect('login')
    else:
        form = AdminUserCreationForm()
    return render(request, 'users/register_admin.html', {'form': form})


def user_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            
            if user.is_patient:
                return redirect('patient_dashboard')
            elif user.is_doctor:
                return redirect('doctor_dashboard')
            elif user.is_admin or user.is_superuser:
                return redirect('admin_dashboard')
            else:
                return redirect('dashboard')
        else:
            messages.error(request, "Invalid username or password")
    return render(request, 'users/login.html')


def user_logout(request):
    logout(request)
    messages.info(request, "Logged out successfully.")
    return redirect('login')



@login_required
def patient_dashboard(request):
    
    patient_profile = None
    appointments = []

    if hasattr(request.user, 'patientprofile'):
        patient_profile = request.user.patientprofile
        
        appointments = Appointment.objects.filter(
            patient=patient_profile
        ).order_by('-date', '-time')

    context = {
        'appointments': appointments,
    }
    return render(request, 'users/patient_dashboard.html',context)


@login_required
def doctor_dashboard(request):
    doctor_profile = None
    appointments = []

    if hasattr(request.user, 'doctorprofile'):
        doctor_profile = request.user.doctorprofile
       
        appointments = Appointment.objects.filter(
            doctor=doctor_profile
        ).order_by('date', 'time')

    context = {
        'appointments': appointments,
    }
    return render(request, 'users/doctor_dashboard.html',context)


@login_required
def admin_dashboard(request):
    return render(request, 'users/admin_dashboard.html')


@login_required
def dashboard(request):
    return render(request, 'users/dashboard.html')