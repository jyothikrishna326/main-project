from django import forms
from users.models import Appointment  


class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = '__all__'
        widgets = {
            'patient': forms.Select(attrs={'class': 'form-select'}),
            'doctor': forms.Select(attrs={'class': 'form-select'}),
            'appointment_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'appointment_time': forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}),
            'reason_for_visit': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Reason for visit'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
        }