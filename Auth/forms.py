from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    class Meta:
        model = User
        fields = [
            'username',
            'password1',
            'password2',
            'email',
        ]
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['username'].help_text = None
        self.fields['password1'].help_text = None
        self.fields['password2'].help_text = None

        self.fields['username'].widget.attrs.update({
        'placeholder': 'Enter username'
        })

        self.fields['password1'].widget.attrs.update({
        'placeholder': 'Enter password'
        })

        self.fields['password2'].widget.attrs.update({
        'placeholder': 'Confirm password'
        })

        self.fields['email'].widget.attrs.update({
        'placeholder': 'Enter email'
        })

class LoginForm(forms.Form):
    username = forms.CharField()
    password = forms.CharField(
        widget=forms.PasswordInput
    )













