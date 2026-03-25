from . import models
from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm


class StudentForm(forms.ModelForm):

    password = forms.CharField(widget=forms.PasswordInput())
    
    class Meta:
        model = models.Student
        fields = '__all__'
        lables = {
            'name' : "Full Name",
            'email' : "Email address",
            'phone' : "Phone number",
            'photo' : "Upload File",
        }
        help_texts = {
            'email': "Don't share your email",
            'password': "Password is your secqurity.",
        }

class SignupForm(UserCreationForm) :
    class Meta:
        model = User
        fields = [ 'username', 'email', 'password1', 'password2' ]