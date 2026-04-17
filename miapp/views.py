from django.shortcuts import render


def login_view(request):
    return render(request, 'miapp/login.html')


def registro_view(request):
    return render(request, 'miapp/registro.html')


def dashboard_view(request):
    return render(request, 'miapp/dashboard.html')
