from django import forms
from .models import traiteurs
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class ContactForm(forms.ModelForm):
    class Meta:
        model = traiteurs
        fields = ['nomComplet','specialite','description',
                  'adress','email','telephone','image'
                  ]
    
