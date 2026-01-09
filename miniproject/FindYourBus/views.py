from django.shortcuts import render,redirect
from django.contrib.auth import authenticate,login,logout
from django.contrib import messages
from .forms import Registeruserform,profileForm
from .models import usersprofile,Bus
from datetime import date

# Create your views here.


def registerpage(request):
    if request.method == 'POST':
        form = Registeruserform(request.POST)
        if form.is_valid():
            form.save()
            return redirect(loginpage)   
    else:
        form = Registeruserform()   

    return render(request, 'registeruser.html', {'form': form})


def loginpage(request):
    if request.method == 'POST':
        usern = request.POST.get('userna')
        passw = request.POST.get('pass')
        user = authenticate(request, username=usern, password=passw)
        if user:
            login(request,user)
            messages.success(request, 'user has logged in 🚌')
            return redirect('/findyourbus/mainpage')
        else:
            messages.error(request,'Incorrect Username or Password')

    return render(request, 'loggin.html')





def logoutpage(request):
    logout(request)
    messages.success(request, 'User Logged out successfully')
    return redirect('/findyourbus/loginpage')  


def profilepage(request):
    pro = usersprofile.objects.get(bususer=request.user)


    return render(request, 'userprofile.html',{'pro':pro})


def basepage(request):
    return render(request,'base.html')


def mainpage(request):
    return render(request,'FindYourBus.html',{"today": date.today()})






def buspage(request):
    from_place = request.GET.get('from_place')
    to_place = request.GET.get('to_place')
    journey_date = request.GET.get('journey_date')

    buses = Bus.objects.filter(
        from_place__iexact=from_place,
        to_place__iexact=to_place,
        travel_date=journey_date
    )

    return render(request, 'buspage.html' ,{'buses': buses})



def payment_page(request, bus_id):
    return render(request, 'payment_gateway.html',{'bus_id':bus_id})


def booking_confirmed(request):
    return render(request, 'booking_confirmed.html')


def mycount(request):
    c = request.session.get('count',0)
    c=c+1
    request.session['count'] = c
    return render(request,'count.html',{'c':c})