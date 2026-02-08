from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver

# Create your models here.
class student(models.Model):
    name = models.CharField(max_length=100)
    rollno = models.CharField(max_length=20,unique=True)
    fname = models.CharField(max_length=100)
    mname = models.CharField(max_length=100)
    student_class = models.CharField(max_length=20)
    section = models.CharField(max_length=10)
    class_result = models.CharField(max_length=20)
    password = models.CharField(max_length=100,default="student123")

    def __str__(self):
        return self.rollno


class Result(models.Model):
    student = models.OneToOneField(student,on_delete= models.CASCADE,related_name="marks")
    chemistry = models.IntegerField(default=0)
    maths = models.IntegerField(default=0)
    physics = models.IntegerField(default=0)
    java = models.IntegerField(default=0)
    dccn = models.IntegerField(default=0)
    total = models.IntegerField(default=0)
    grade = models.CharField(max_length=5,default='F')
    result_status = models.CharField(max_length=10,default="Fail")   
    def save(self,*args,**kwargs):
        self.total = self.chemistry + self.physics + self.maths + self.java + self.dccn 
        
        if self.total >= 450:
            self.grade = "O"
        elif self.total >= 400:
            self.grade = "A1"
        elif self.total >= 350:
            self.grade = "A2"
        elif self.total >= 300:
            self.grade = "B"
        elif self.total >= 250:
            self.grade ="C"
        elif self.total >= 200:
            self.grade ="D"                
        elif self.total >= 150 :
            self.grade = "E"
        else:
            self.grade = "F"
        if self.grade == "F":
            self.result_status = "Fail"
        else :
            self.result_status = "Pass"
        super().save(*args,**kwargs)
    def __str__(self):
        return f"Result - {self.student.rollno}"

class Attendance(models.Model):
    
    student = models.ForeignKey(student,on_delete= models.CASCADE)
    date = models.DateField()
    status = models.CharField(max_length=10,choices=[("Present","Present"),("Absent","Absent")],default="Present")

    def __str__(self):
        return f"{self.student.rollno} - {self.date} - {self.status}"
    
def create_result(sender,instance,created,**kwargs):
    if created:
        Result.objects.create(student=instance)
    