from django.db import models

class DeparmentModel(models.Model):
    deptname=models.CharField(max_length=100, null=True)
    location=models.CharField(max_length=100, null=True)

    def __str__(self):
        return self.deptname
    
class DoctorModel(models.Model):
    SPECIALIZATION_CHOICES=[
        ("Medicine","Medicine"),
        ("Orthopedic","Orthopedic"),
        ("Neuro","Neuro"),
        ("Surgery","Surgery"),
    ]
    drname=models.CharField(max_length=100, null=True)
    specialization=models.CharField(choices=SPECIALIZATION_CHOICES, default='Medicine', max_length=100, null=True)
    phone=models.CharField(max_length=20, null=True)
    email=models.EmailField(unique=True, null=True)
    department=models.ForeignKey(DeparmentModel, on_delete=models.CASCADE, related_name='drdepartment', max_length=100, null=True)

    def __str__(self):
        return self.drname

class PatientModel(models.Model):
    GENDER_CHOICES=[
        ("Male","Male"),
        ("Female","Female"),
        ("Other","Other"),
    ]
    patientname=models.CharField(max_length=100, null=True)
    age=models.IntegerField(max_length=10, null=True)
    gender=models.CharField(choices=GENDER_CHOICES, default='Male', max_length=10, null=True)
    phone=models.CharField(max_length=20, null=True)
    address=models.TextField(max_length=200, null=True)
    doctorname=models.ForeignKey(DoctorModel, on_delete=models.CASCADE, related_name='patient_doctor', null=True)

    def __str__(self):
        return self.patientname+"-"+self.doctorname.drname

class AppointmentModel(models.Model):
    STATUS_CHOICES=[
        ("Pending","Pending"),
        ("Completed","Completed"),
        ("Cancelled","Cancelled"),
    ]
    patient_name=models.ForeignKey(PatientModel, on_delete=models.CASCADE, related_name='appointment_patient', null=True)
    doctor_name=models.ForeignKey(DoctorModel, on_delete=models.CASCADE, related_name='appointment_doctor', null=True)
    appointment_date=models.DateTimeField(null=True)
    status=models.CharField(choices=STATUS_CHOICES, default='Pending', max_length=20, null=True)

    def __str__(self):
        return self.patient_name