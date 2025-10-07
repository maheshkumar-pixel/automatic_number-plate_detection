from django import forms
from .models import Vehicle

class VehicleImageForm(forms.ModelForm):
    class Meta:
        model = Vehicle
        fields = ['plate_image']
