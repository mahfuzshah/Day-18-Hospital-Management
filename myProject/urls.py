
from django.contrib import admin
from django.urls import path
from myApp.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', homePage, name='home'),
    path('departments', departmentPage, name='departments'),
    path('doctors', doctorPage, name='doctors'),
    path('patients', patientPage, name='patients'),
    path('appointments', appointmentPage, name='appointments'),

    path('doctordelete/<int:id>/', doctordeletePage, name='doctordelete'),
    path('departmentdelete/<int:id>/', departmentdeletePage, name='departmentdelete'),
    path('patientdelete/<int:id>/', patientdeletePage, name='patientdelete'),
    
    path('editdoctors/<int:id>/', editdoctorPage, name='editdoctors'),
    path('editdepartments/<int:id>/', editdepartmentPage, name='editdepartments'),
    path('editpatients/<int:id>/', editpatientPage, name='editpatients'),

]
