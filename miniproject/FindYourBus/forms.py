from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import usersprofile


class Registeruserform(UserCreationForm):
    class Meta:
        model = User
        fields =['username','email']


class profileForm(forms.ModelForm):
    class Meta:
        model = usersprofile
        exclude = ['user']
        