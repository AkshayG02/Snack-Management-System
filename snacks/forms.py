from django import forms
from .models import Snack

class SnackForm(forms.ModelForm):
    class Meta:
        model = Snack
        fields = ['name','category','price','description','is_available','image']