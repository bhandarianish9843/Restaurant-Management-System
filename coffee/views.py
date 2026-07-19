from django.shortcuts import render
from django.http import HttpResponse
from .models import Coffee
def home(request):
    coffee = Coffee.objects.all()
    return render(request, 'homec.html', {'coffee': coffee})

