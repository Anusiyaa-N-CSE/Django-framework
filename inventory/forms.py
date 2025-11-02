from django import forms
from .models import Asset, Facility

class FacilityForm(forms.ModelForm):
    class Meta:
        model = Facility
        fields = ['name']  # include only the fields you have in Facility

class AssetForm(forms.ModelForm):
    class Meta:
        model = Asset
        fields = ['name', 'category', 'serial_number', 'facility', 'purchase_date', 'value']
        widgets = {
            'purchase_date': forms.DateInput(attrs={'type': 'date'})  # gives a date picker in the form
        }


