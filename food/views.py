from django.shortcuts import render
from django.http import HttpResponse
from .models import Food
def home(request):
    food = Food.objects.all()
    return render(request, 'homef.html', {'food': food})
