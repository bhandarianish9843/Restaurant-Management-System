from django.contrib import admin
from .models import Deserts

class DesertsAdmin(admin.ModelAdmin):
    list_display=('name', 'price', 'quantity')

admin.site.register(Deserts, DesertsAdmin)
