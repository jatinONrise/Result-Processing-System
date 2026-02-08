from django.contrib import admin
from .models import student,Result,Attendance
# Register your models here.
admin.site.register(student)
admin.site.register(Result)
admin.site.register(Attendance)
class studentAdmin(admin.ModelAdmin):
    list_display = ("rollno",'name','student_class','section')
    search_fields = ('rollno','name')
    list_filter = ('student_class','section')

class ResultAdmin(admin.ModelAdmin):
    list_display = ('student','total','grade','result_status')
    list_filter = ('grade',)