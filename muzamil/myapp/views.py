from django.shortcuts import render, redirect, get_object_or_404
from django.shortcuts import redirect, render
from .models import Student

# Create your views here.

def home(request):
     students=Student.objects.all()
     return render(request,'home.html', {'students': students})

def psot(request):
    if request.method=='POST':
            name=request.POST.get('name')
            age=request.POST.get('age')
            branch=request.POST.get('branch')
            enrollment_date=request.POST.get('enrollment_date')
            is_active=request.POST.get('is_active')=='on'
            student=Student(name=name,age=age,branch=branch,enrollment_date=enrollment_date,is_active=is_active)
            student.save()
            return redirect('home')
    return render(request, 'post.html')

def update(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        student.name = request.POST.get('name')
        student.age = request.POST.get('age')
        student.branch = request.POST.get('branch')
        student.enrollment_date = request.POST.get('enrollment_date')
        student.is_active = 'is_active' in request.POST
        student.save()

        return redirect('home')

    return render(request, 'update.html', {'student': student})

def delete(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect('home')