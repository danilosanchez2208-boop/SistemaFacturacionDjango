from django import forms
from .models import Cliente, Producto, Factura

class ClienteForm(forms.ModelForm):
    class Meta:
        model = Cliente
        fields = "__all__"


class ProductoForm(forms.ModelForm):
    class Meta:
        model = Producto
        fields = "__all__"


class FacturaForm(forms.ModelForm):
    class Meta:
        model = Factura
        fields = ['cliente', 'fecha']

        widgets = {
            'fecha': forms.DateInput(attrs={
                'type': 'date'
            })
        }