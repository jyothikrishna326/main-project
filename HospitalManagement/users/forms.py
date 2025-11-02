from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User, PatientProfile, DoctorProfile



class AdminUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("username", "email", "password1", "password2")



class PatientRegistrationForm(UserCreationForm):
    phone = forms.CharField(max_length=15)
    age = forms.IntegerField()
    gender = forms.ChoiceField(choices=[('Male', 'Male'), ('Female', 'Female'), ('Other', 'Other')])
    address = forms.CharField(widget=forms.Textarea, required=False)
    blood_group = forms.CharField(max_length=5, required=False)

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2', 'phone', 'age', 'gender', 'address', 'blood_group']

    def save(self, commit=True):
        user = super().save(commit=False)
        user.is_patient = True
        if commit:
            user.save()
            PatientProfile.objects.create(
                user=user,
                phone=self.cleaned_data['phone'],
                age=self.cleaned_data['age'],
                gender=self.cleaned_data['gender'],
                address=self.cleaned_data['address'],
                blood_group=self.cleaned_data['blood_group']
            )
        return user



class DoctorRegistrationForm(UserCreationForm):
    phone = forms.CharField(max_length=15)
    specialization = forms.CharField(max_length=100)
    department = forms.CharField(max_length=100, required=False)
    available_from = forms.TimeField(required=False)
    available_to = forms.TimeField(required=False)

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2', 'specialization', 'phone', 'department']

    def save(self, commit=True):
        user = super().save(commit=False)
        user.is_doctor = True
        if commit:
            user.save()
            DoctorProfile.objects.create(
                user=user,
                specialization=self.cleaned_data['specialization'],
                phone=self.cleaned_data['phone'],
                department=self.cleaned_data.get('department'),
                available_from=self.cleaned_data.get('available_from'),
                available_to=self.cleaned_data.get('available_to'),
            )
        return user