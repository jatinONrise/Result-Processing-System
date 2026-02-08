from django.http import HttpResponse
from django.shortcuts import render,redirect
from .models import student,Result
def home(request):
    return HttpResponse("Result Processing System-Django backend running")
# Create your views here.
def student_login(request):
    if request.method == 'POST' :
        rollno = request.POST.get("rollno")
        password = request.POST.get("password")

        try :
            student_obj = student.objects.get(rollno = rollno)
        except student.DoesNotExist:
            return render(request,"student_login.html",{"error ":"Invalid Roll Number !"})
        request.session["rollno"] = student_obj.rollno
        return redirect("student_dashboard")
    return render(request,"core/student_login.html")

def student_dashboard(request):
    rollno = request.session.get("rollno")
    if not rollno:
        return redirect("student_login")
    student_obj = student.objects.get(rollno=rollno)
    result = Result.objects.filter(student=student_obj).first()
    return render(request,"core/student_dashboard.html",{
        "student" : student_obj,
        "result" : result,
    })