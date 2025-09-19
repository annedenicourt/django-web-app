from django import forms
from listings.models import Band,Listing

class ContactUsForm(forms.Form):
    name = forms.CharField(required=False)
    email = forms.EmailField(error_messages={
        'required': 'Ce champ est obligatoire.',         
        'invalid': 'Veuillez entrer une adresse email valide.'
    })
    message = forms.CharField(error_messages={'required': 'Ce champ est obligatoire.'})

class BandForm(forms.ModelForm):
   class Meta:
        model = Band
        exclude = ('active', 'official_homepage')

class ListForm(forms.ModelForm):
   class Meta:
        model = Listing
        fields = '__all__'