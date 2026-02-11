
from app.models import*
# Create your views here.

from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth.hashers import make_password
from .models import Details
django.contrib.auth.models.User


def register(request):
    if request.method == 'POST':
        name = request.POST.get('nm')
        pno = request.POST.get('pno')
        eml = request.POST.get('eml')
        un = request.POST.get('un')
        pw = request.POST.get('pw')
        cpw = request.POST.get('cpw')

        if not all([name, pno, eml, un, pw, cpw]):
            return HttpResponse("All fields are required")

        if pw != cpw:
            return HttpResponse("Password does not match")

        if Details.objects.filter(un=un).exists():
            return HttpResponse("Username already exists")

        if Details.objects.filter(email=eml).exists():
            return HttpResponse("Email already registered")

        hashed_password = make_password(pw)

        user = Details(
            nm=name,
            pno=pno,
            email=eml,
            un=un,
            pw=hashed_password
        )
        user.save()

        return redirect('login')   # better than render

    return render(request, 'register.html')



def login(request):
    if request.method == 'POST':
        un = request.POST.get('un')
        pw = request.POST.get('pw')

        try:
            user = Details.objects.get(un=un)
        except Details.DoesNotExist:
            return HttpResponse("User Not Found")

        if check_password(pw, user.pw):
            request.session['user_id'] = user.id
            return HttpResponse("Logged in Successfully")

        return HttpResponse("Invalid Password")

    return render(request, 'login.html')