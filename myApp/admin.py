from django.contrib import admin
from django.contrib import admin
from myApp.models import *

admin.site.register(DeparmentModel),
admin.site.register(DoctorModel),
admin.site.register(PatientModel),
admin.site.register(AppointmentModel),

