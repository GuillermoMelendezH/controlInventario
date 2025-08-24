# recepcion/forms_estado.py
from django import forms
from .models import Recepcion

class EstadoUpdateForm(forms.ModelForm):
    class Meta:
        model = Recepcion
        fields = ['Estado']  # << solo este campo

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['Estado'].widget.attrs.update({'class': 'form-select'})

