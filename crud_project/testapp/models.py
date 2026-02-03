from django.db import models

# Create your models here.
class Employee(models.Model):
    esno=models.IntegerField()
    ename=models.CharField(max_length=50)
    esal=models.IntegerField()
    eaddr=models.CharField(max_length=250)