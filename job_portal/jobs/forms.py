from django import forms
from .models import Application

class ApplicationForm(forms.ModelForm):
    class Meta:
        model=Application
        fields=['email','resume']

        help_texts = {
            'resume': ('Only .pdf File Accessed....!' ,)
        }




