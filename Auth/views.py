from django.shortcuts import render, redirect
from django.contrib.auth import authenticate , login , logout
from . forms import RegisterForm,LoginForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages

def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login_user')
    else:
        form = RegisterForm()
    return render(request,'register.html',{'form':form}) 
   
@login_required
def dashboard(request):
    return render(request,'dashboard.html') 

def login_user(request):
    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request,
                username = username,
                password = password
            )
            if user is not None:
                login(request,user)
                return redirect('dashboard')
            else:
                messages.error(
                request,
                "User does not exist or password is incorrect"
            )
    else:
        form = LoginForm()
    return render(request,'login.html',{'form':form})            
 
def logout_user(request):
    logout(request)
    return redirect('login_user')


