from django.shortcuts import render,redirect
from django.http import HttpResponse
from . import forms
from . import models
from django.views.generic import ListView
from django.contrib import messages
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import authenticate, login, logout


# Create your views here.
def create(request):
    
    if request.method == "POST":
        form = forms.StudentForm(request.POST, request.FILES )
        if form.is_valid():
            form.save()
            return HttpResponse("Student object create successfully.")

    else:
        form = forms.StudentForm()

    return render(request, 'student/create.html', {'form':form})


# def student_list(request):
#     # if request.method == 'GET':
#     student = models.Student.objects.all()
#     return render(request,'student/student_list.html', {'Students': student})

class Student_list(ListView):
    model = models.Student
    template_name = 'student/student_list.html'
    context_object_name = 'Students'

def update_student(request,id):
    student = models.Student.objects.get(id=id)
    form = forms.StudentForm(instance=student)
    if request.method == 'POST':
        form = forms.StudentForm(request.POST, request.FILES, instance=student)
        if form.is_valid():
            form.save()
            return redirect('students')
    return render(request, 'student/update_student.html', {'form':form})

# class Update_student_view(UpdateView):
#     pass

def home(request):
    return render(request, 'student/home.html')

def delet_student(request,id):
    student = models.Student.objects.get(id=id)

    if request.method == 'POST':

        student.delete()
        messages.success(request, "Student deleted.")
        return redirect('home')
    return render(request, 'student/student_delete.html', {'student': student})

def signup(request):
    if request.method == 'POST':
        form = forms.SignupForm(request.POST)
        form.is_valid()
        form.save()
        messages.success(request, "Account create successfully.")
        return redirect('home')
    else:
        form = forms.SignupForm()
    

    return render(request, 'student/signup.html', {'form': form})

def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(data = request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)

            if user is not None:
                login(request,user)
                messages.success(request,"Login Suessful")
                return redirect('home')
            else:
                messages.error(request, "Invalid credentials")

    else:
        form = AuthenticationForm()
    return render(request, 'student/signup.html',{'form':form})


def user_logout(request):
    logout(request)
    messages.success(request,'LogOut successful')
    return redirect('home')