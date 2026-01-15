from django.contrib import admin
from .models import Teacher
# Register your models here.

class TeacherAdmin (admin.ModelAdmin):
    list_display = ('user','profile_pic','address','mobile','status','salary')

admin.site.register(Teacher,TeacherAdmin)