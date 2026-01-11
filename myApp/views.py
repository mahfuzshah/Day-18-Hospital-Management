from django.shortcuts import render,redirect
from myApp.models import *

def homePage(req):

    return render(req, 'home.html')


def departmentPage(req):
    if req.method == "POST":
        DeparmentModel(
            deptname=req.POST.get('deptname'),
            location=req.POST.get('location'),
            ).save()

    context={
        'depts': DeparmentModel.objects.all(),
    }
    return render(req, 'departments.html', context)

def departmentdeletePage(req,id):
    DeparmentModel.objects.get(id=id).delete()
    return redirect('departments')

def editdepartmentPage(req,id):
    
    dept=DeparmentModel.objects.get(id=id)
    if req.method == "POST":
        DeparmentModel(
            id=id,
            deptname=req.POST.get('deptname'),
            location=req.POST.get('location'),
            ).save()
        return redirect('departments')

    context={
        'depts':dept,
    }
    return render(req, 'editdepartments.html', context)
    

                    
def doctorPage(req):

    if req.method == "POST":
        dept=DeparmentModel.objects.get(id=req.POST.get('department'))
        DoctorModel(
            drname=req.POST.get('drname'),
            specialization=req.POST.get('specialization'),
            phone=req.POST.get('phone'),
            email=req.POST.get('email'),
            department=dept,
        ).save()
    
    context={
        'depts': DeparmentModel.objects.all(),
        'doctors': DoctorModel.objects.all(),
    }
    return render(req, 'doctors.html', context)

def doctordeletePage(req,id):
    DoctorModel.objects.get(id=id).delete()
    return redirect('doctors')


def editdoctorPage(req,id):
    doctor=DoctorModel.objects.get(id=id)
    dept=DeparmentModel.objects.all()
    if req.method == "POST":
        dept=DeparmentModel.objects.get(id=req.POST.get('department'))
        DoctorModel(
            id=id,
            drname=req.POST.get('drname'),
            specialization=req.POST.get('specialization'),
            phone=req.POST.get('phone'),
            email=req.POST.get('email'),
            department=dept,
            ).save()
        return redirect('doctors')
    
    context={
        'depts': dept,
        'doctors': doctor,
    }
    return render(req, 'editdoctors.html', context)


def patientPage(req):
    if req.method == "POST":
        doctor=DoctorModel.objects.get(id=req.POST.get('doctorname'))
        PatientModel(
            patientname=req.POST.get('patientname'),
            age=req.POST.get('age'),
            gender=req.POST.get('gender'),
            phone=req.POST.get('phone'),
            address=req.POST.get('address'),
            doctorname=doctor,
        ).save()

    context={
        'doctors':DoctorModel.objects.all(),
        'patients':PatientModel.objects.all(),
    }
    return render(req, 'patients.html', context)

def patientdeletePage(req,id):
    PatientModel.objects.get(id=id).delete()
    return redirect('patients')

def editpatientPage(req,id):
    patient=PatientModel.objects.get(id=id)
    doctors=DoctorModel.objects.all()
    if req.method == "POST":
        doctor=DoctorModel.objects.get(id=req.POST.get('doctorname'))
        PatientModel(
            id=id,
            patientname=req.POST.get('patientname'),
            age=req.POST.get('age'),
            gender=req.POST.get('gender'),
            phone=req.POST.get('phone'),
            address=req.POST.get('address'),
            doctorname=doctor,
            ).save()
        return redirect('patients')

    context={
        'doctors': doctors,
        'patients': patient,
    }
    return render(req, 'editpatients.html', context)


def appointmentPage(req):
    if req.method == "POST":
        patient=PatientModel.objects.get(id=req.POST.get('patient'))
        doctor=DoctorModel.objects.get(id=req.POST.get('doctor'))
        AppointmentModel(
            patient_name=patient,
            doctor_name=doctor,
            appointment_date=req.POST.get('appointment_date'),
            status=req.POST.get('status'),
            ).save()
    context={
        'patients':PatientModel.objects.all(),
        'doctors':DoctorModel.objects.all(),
        'appointments':AppointmentModel.objects.all(),
    }
    return render(req, 'appointments.html', context)