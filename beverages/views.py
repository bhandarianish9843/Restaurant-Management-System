from django.shortcuts import render
from django.http import HttpResponse
from .models import Beverages
def home(request):
    beverages = Beverages.objects.all()
    return render(request, 'homeb.html', {'beverages': beverages})

