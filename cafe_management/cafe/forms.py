from django import forms

from .models import Cafe


class CafeForm(forms.ModelForm):
    class Meta:
        model = Cafe
        fields = ('name', 'opening_time', 'closing_time', 'location')
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Enter cafe name'}),
            'opening_time': forms.TimeInput(attrs={'type': 'time'}),
            'closing_time': forms.TimeInput(attrs={'type': 'time'}),
            'location': forms.TextInput(attrs={'placeholder': 'Enter cafe location'}),
        }
