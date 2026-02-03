import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'crud_project.settings')
django.setup()

from testapp.models import Employee
from random import *
from faker import Faker

def populate(n):
    fake=Faker()
    for i in range(n):
        fesno=randint(1000,9999)
        fename=fake.name()
        fesal=randint(10000,99999)
        feaddr=fake.city()
        emp_record=Employee.objects.get_or_create(
            esno=fesno,
            ename=fename,
            esal=fesal,
            eaddr=feaddr
        )

n=int(input("enter what no. of records have you insert:"))
populate(n)
print(f'{n} no. of records have succesfully inserted ')
