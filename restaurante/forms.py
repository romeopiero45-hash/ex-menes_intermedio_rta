from django import forms
from django.forms import ModelForm
from .models import Pedido, Mesero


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



class MeseroForm(ModelForm):

    class Meta:

        model = Mesero

        fields = ['nombre', 'nacionalidad', 'edad']

        widgets = {

            'nombre': forms.TextInput(
                attrs={'class': 'form-control'}
            ),

            'nacionalidad': forms.TextInput(
                attrs={'class': 'form-control'}
            ),

            'edad': forms.NumberInput(
                attrs={'class': 'form-control', 'min': 1}
            ),

        }