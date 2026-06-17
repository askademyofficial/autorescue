from django import forms
from .models import (
    Vehicle,
    RepairRequest,
    MechanicShop
)


class VehicleForm(forms.ModelForm):
    class Meta:
        model = Vehicle
        fields = [
            'make',
            'model',
            'reg_number',
            'year'
        ]


class MechanicShopForm(forms.ModelForm):
    class Meta:
        model = MechanicShop
        fields = [
            'name',
            'phone',
            'latitude',
            'longitude',
            'address'
        ]


class RepairRequestForm(forms.ModelForm):
    class Meta:
        model = RepairRequest

        fields = [
            'vehicle',
            'fault_description'
        ]