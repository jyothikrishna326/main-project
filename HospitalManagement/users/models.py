from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone
from django.db.models.signals import post_save
from django.dispatch import receiver


class User(AbstractUser):
    is_patient = models.BooleanField(default=False)
    is_doctor = models.BooleanField(default=False)
    is_admin = models.BooleanField(default=False)

    def _str_(self):
        return self.username



class PatientProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone = models.CharField(max_length=15)
    age = models.IntegerField()
    gender = models.CharField(max_length=10)
    address = models.TextField(blank=True, null=True)
    blood_group = models.CharField(max_length=5, blank=True, null=True)

    def _str_(self):
        return f"Patient: {self.user.username}"

    class Meta:
        verbose_name_plural = "Patients"



class DoctorProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    specialization = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    department = models.CharField(max_length=100, blank=True, null=True)
    available_from = models.TimeField(blank=True, null=True)
    available_to = models.TimeField(blank=True, null=True)

    def _str_(self):
        return f"Dr. {self.user.username} ({self.specialization})"

    class Meta:
        verbose_name_plural = "Doctors"



class Appointment(models.Model):
    patient = models.ForeignKey(PatientProfile, on_delete=models.CASCADE)
    doctor = models.ForeignKey(DoctorProfile, on_delete=models.CASCADE)
    appointment_date = models.DateField(default=timezone.now)
    appointment_time = models.TimeField(blank=True, null=True)
    reason_for_visit = models.TextField(blank=True, null=True)
    status = models.CharField(
        max_length=20,
        choices=[
            ('Pending', 'Pending'),
            ('Confirmed', 'Confirmed'),
            ('Completed', 'Completed'),
            ('Cancelled', 'Cancelled'),
        ],
        default='Pending'
    )

    def _str_(self):
        return f"Appointment ({self.patient.user.username} with Dr. {self.doctor.user.username} on {self.appointment_date})"

    class Meta:
        verbose_name_plural = "Appointments"



class MedicalRecord(models.Model):
    patient = models.ForeignKey(PatientProfile, on_delete=models.CASCADE)
    doctor = models.ForeignKey(DoctorProfile, on_delete=models.SET_NULL, null=True)
    appointment = models.ForeignKey(Appointment, on_delete=models.SET_NULL, null=True, blank=True)
    diagnosis = models.TextField()
    prescription = models.TextField()
    date = models.DateField(default=timezone.now)

    def _str_(self):
        return f"Record for {self.patient.user.username} - {self.date}"

    class Meta:
        verbose_name_plural = "Medical Records"


class Bill(models.Model):
    patient = models.ForeignKey(PatientProfile, on_delete=models.CASCADE)
    appointment = models.OneToOneField(Appointment, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_status = models.CharField(
        max_length=20,
        choices=[('Pending', 'Pending'), ('Paid', 'Paid')],
        default='Pending'
    )
    payment_date = models.DateTimeField(blank=True, null=True)
    payment_id = models.CharField(max_length=100, blank=True, null=True)  # from Razorpay/Stripe
    created_at = models.DateTimeField(auto_now_add=True)

    def _str_(self):
        return f"Bill #{self.id} - {self.patient.user.username} - {self.amount}"

    class Meta:
        verbose_name_plural = "Bills"


@receiver(post_save, sender=User)
def create_user_profiles(sender, instance, created, **kwargs):
    if created:
        if instance.is_patient:
            PatientProfile.objects.create(user=instance)
        elif instance.is_doctor:
            DoctorProfile.objects.create(user=instance)