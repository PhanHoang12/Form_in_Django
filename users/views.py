from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import AuthenticationForm
from .forms import RegisterForm

def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data["password"])
            user.save()
            return redirect('user_login')
    else:
        form = RegisterForm()
    return render(request, 'users/register.html', {'form':form})
def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data = request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            request.session['user_id'] = user.id
            return redirect('/list')
    else:
        form = AuthenticationForm()
    return render(request, 'users/login.html', {'form': form})
def custom_logout(request):
    # Xóa thông tin sessionj
    logout(request) 
    return redirect('/users/login/')

# Create your views here.
