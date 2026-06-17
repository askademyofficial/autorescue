from django.contrib import admin
from .models import MechanicShop, Vehicle, RepairRequest

admin.site.register(MechanicShop)
admin.site.register(Vehicle)
admin.site.register(RepairRequest)
