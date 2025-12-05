from django.shortcuts import render, redirect
from .models import User

def register(request):
    if request.method == "POST":
        name = request.POST['name']
        email = request.POST['email']
        password = request.POST['password']

        user = User(name=name, email=email, password=password)
        user.save()

        return redirect('success')

    return render(request, 'myapp/register.html')


def success(request):
    return render(request, 'myapp/success.html') 