from django.shortcuts import render
from app.forms import *
from django.http import HttpResponse,HttpResponseRedirect
from django.core.mail import send_mail
from django.contrib.auth import authenticate,login,logout
from django.urls import reverse
from django.contrib.auth.decorators import login_required

# Create your views here.
def home(request):
    if request.session.get('username'):
        username=request.session.get('username')
        d={'username':username}
        return render(request,'home.html')
    return render(request,'home.html')


def registration(request):
    EUMFO=UserMF()
    EPMFO=ProfileMF()
    d={'EUMFO':EUMFO,'EPMFO': EPMFO}

    if request.method=='POST' and request.FILES:
        NMUMFDO=UserMF(request.POST)
        NMPMFDO=ProfileMF(request.POST,request.FILES)
        if NMUMFDO.is_valid() and NMPMFDO.is_valid():
             MUMFDO=NMUMFDO.save(commit=False)
             pw=NMUMFDO.cleaned_data['password']
             MUMFDO.set_password(pw)
             MUMFDO.save()
             #done user
             MPMFDO=NMPMFDO.save(commit=False)
             MPMFDO.username=MUMFDO
             MPMFDO.save()
             
             return HttpResponse('Registration Successfull')
        else:    
             return HttpResponse('invalid data')

    return render(request,'registration.html',d)

def user_login(request):
    if request.method=='POST':
        username=request.POST['un']
        password=request.POST['pw']
        user=authenticate(username=username,password=password)

        if user and user.is_active:
            login(request,user)
            request.session['username']=username
            return HttpResponseRedirect(reverse('home'))
        else:
            return HttpResponse('u r not an authenticated user')
    return render(request,'user_login.html')



@login_required
def user_logout(request):
    logout(request)
    return HttpResponseRedirect(reverse('home'))


@login_required
def display_details(request):
    LUN=request.session.get('username')
    UO=User.objects.get(username=LUN)
    PO=Profile.objects.get(username=UO)
    d={'UO':UO,'PO':PO}
    return render(request,'display_details.html',d)


@login_required
def change_password(request):

    if request.method=='POST':
        pw=request.POST['np']
        LUN=request.session.get('username')
        UO=User.objects.get(username=LUN)
        UO.set_password(pw)
        UO.save()
        return HttpResponse('password changed successfully')
    return render(request,'change_password.html')
