from django.shortcuts import render
from django.http import HttpResponse
from .models import Deserts
def home(request):
    deserts = Deserts.objects.all()
    return render(request, 'homed.html', {'deserts': deserts})
