from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),  
   
    path('register/patient' ,views.patient_register,name='patient_register'),
    path('expert-doctors/', views.expert_doctors, name='expert_doctors'),
    path('appointments/new/', views.create_appointment, name='create_appointment'),
    path("expert-doctors/appointment/", views.appointment_form, name="appointment_form"),

    
   

]   

