from django import forms
from .models import Recepcion

class RecepcionForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super(RecepcionForm, self).__init__(*args, **kwargs)
        self.fields['Equipo'].widget.attrs.update({'class': 'form-control'})
        self.fields['Estado'].widget.attrs.update({'class': 'form-control'})

    class Meta:
        model = Recepcion
        exclude = []

        