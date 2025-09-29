from django.shortcuts import render,redirect
from django.contrib.auth.forms import AuthenticationForm,PasswordChangeForm
from .forms import UserRegisterForm, UserUpdateForm
from django.contrib.auth import login,authenticate
from django.contrib.auth.decorators import login_required
from movies.models import movie , Booking

def register(request):
    
    if request.method =="POST":
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            form.save()
            username=form.cleaned_data.get('username')
            password=form.cleaned_data.get('password1')
            user=authenticate(username=username,password=password)
            login(request,user)
            return redirect('profile')
    else:
            form=UserRegisterForm()
            return render(request, 'user/register.html',{'form':form})
        

def login_view(request):
    if request.method =="POST":
        form = AuthenticationForm(request,data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request,user)
            return redirect('home')
    else:
        form=AuthenticationForm()


    return render(request, 'user/login.html',{'form':form})

@login_required
def profile(request):
    bookings= Booking.objects.filter(user=request.user)
    if request.method =="POST":
         u_form=UserUpdateForm(request,instance=request.POST)
         if u_form.is_valid():
             user=u_form.get_user()
             login(request,user)
             return redirect('profile')
    else:
        u_form=UserUpdateForm(instance=request.user)
    
    return render(request,'user/profile.html',{'u_form' : u_form,  'bookings':bookings})
    
@login_required
def reset_password(request):
    if request.method =="POST":
         form=PasswordChangeForm(request.user,request.POST)
         if form.is_valid():
             form.save()
             return redirect('home')
    else:
        form=PasswordChangeForm(request.user)

    return render(request,'user/reset_password.html',{'form' : form})
    

def home(request):
    recommended = movie.objects.all()[:2]   # pick first 6, or any logic
    return render(request, "user/home.html", {"recommended_movies": recommended})







