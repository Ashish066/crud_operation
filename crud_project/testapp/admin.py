from django.contrib import admin
from testapp.models import Employee
# Register your models here.
class employeeAdmin(admin.ModelAdmin):
    list_display=['esno','ename','esal','eaddr']

admin.site.register(Employee,employeeAdmin)