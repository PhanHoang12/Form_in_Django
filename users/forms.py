from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import AuthenticationForm

class RegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    confirm_password = forms.CharField(widget=forms.PasswordInput)
    class Meta:
        model = User
        fields = ['username', 'email', 'password']
    def clean(self):
        clean_data = super().clean()
        pw = clean_data.get("password")
        confirm_pw = clean_data.get("confirm_password")
        if pw != confirm_pw:
            raise forms.ValidationError("Mật khẩu không khớp")
        