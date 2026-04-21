from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Celebrity, CelebrityPhoto


class CustomUserCreationForm(UserCreationForm):
    username = forms.CharField(required=True, min_length=4, max_length=16, help_text='4 to 16 characters')
    email = forms.EmailField(required=True, help_text='Required. Enter a valid email address.')

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']