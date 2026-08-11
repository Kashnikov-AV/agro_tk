from django import forms
from .models import Tk, Valve, Record
from datetime import date
from crispy_forms.helper import FormHelper


class RecordForm(forms.ModelForm):
    class Meta:
        model = Record
        fields = ['ec', 'ph', ]
        widgets = {
            #'date': forms.SelectDateWidget()
            'date': forms.DateTimeInput()
        }
        labels = ['EC', 'PH', 'Клапан']
