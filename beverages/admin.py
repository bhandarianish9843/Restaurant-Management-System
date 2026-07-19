from django.contrib import admin
from .models import Beverages

class BeveragesAdmin(admin.ModelAdmin):
    list_display=('name', 'price', 'quantity')

admin.site.register(Beverages, BeveragesAdmin)
