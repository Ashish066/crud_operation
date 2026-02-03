from django.shortcuts import render,redirect
from testapp.models import Employee
from testapp.forms import insertform
# Create your views here.
def home_view(request):
    records=Employee.objects.all()
    return render(request,'testapp/home.html',{'records':records})


def insert_view(request):
    form=insertform()
    if request.method=='POST':
        form=insertform(request.POST)  
        if form.is_valid():
            form.save()
            return redirect('/')

    return render(request,'testapp/insert.html',{'form':form})



def delet_view(request,id):
    employee=Employee.objects.get(id=id)
    employee.delete()
    print(id)
    return redirect('/')


def update_view(request,id):
    employee=Employee.objects.get(id=id)
    form=insertform(instance=employee)
    if request.method=='POST':
        form=insertform(request.POST,instance=employee)
        if form.is_valid():
            form.save()
        return redirect('/')
    
    return render(request,'testapp/update.html',{'form':form})