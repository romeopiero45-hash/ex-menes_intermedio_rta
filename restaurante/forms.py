from django import forms
from django.forms import ModelForm
from .models import Pedido


class PedidoForm(ModelForm):

    class Meta:

        model = Pedido

        fields = [
            'fecha',
            'comensal',
            'mesero',
            'plato'
        ]

        widgets = {

            'fecha': forms.DateInput(
                format='%Y-%m-%d',
                attrs={
                    'class': 'form-control',
                    'type': 'date'
                }
            ),

            'comensal': forms.Select(
                attrs={
                    'class': 'form-select'
                }
            ),

            'mesero': forms.Select(
                attrs={
                    'class': 'form-select'
                }
            ),

            'plato': forms.Select(
                attrs={
                    'class': 'form-select'
                }
            ),

        }