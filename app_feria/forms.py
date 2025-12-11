from django import forms
from .models import PuestoComida, JuegoMecanico, Personal, Cliente, Boleto

class ClienteForm(forms.ModelForm):
    class Meta:
        model = Cliente
        fields = '__all__'
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'apellido': forms.TextInput(attrs={'class': 'form-control'}),
            'telefono': forms.TextInput(attrs={'class': 'form-control'}),
            'correo': forms.EmailInput(attrs={'class': 'form-control'}),
            'fecha_reg': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
        }

class PersonalForm(forms.ModelForm):
    class Meta:
        model = Personal
        fields = '__all__'
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'apellido': forms.TextInput(attrs={'class': 'form-control'}),
            'puesto': forms.TextInput(attrs={'class': 'form-control'}),
            'telefono': forms.TextInput(attrs={'class': 'form-control'}),
            'salario': forms.NumberInput(attrs={'class': 'form-control'}),
        }

class JuegoMecanicoForm(forms.ModelForm):
    class Meta:
        model = JuegoMecanico
        fields = '__all__'
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'tipo': forms.TextInput(attrs={'class': 'form-control'}),
            'capacidad': forms.NumberInput(attrs={'class': 'form-control'}),
            'estado': forms.TextInput(attrs={'class': 'form-control'}),
            'altura_min': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'encargado': forms.Select(attrs={'class': 'form-select'}),
        }

class PuestoComidaForm(forms.ModelForm):
    class Meta:
        model = PuestoComida
        fields = '__all__'
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'ubicacion': forms.TextInput(attrs={'class': 'form-control'}),
            'horario': forms.TextInput(attrs={'class': 'form-control'}),
            'tipo': forms.TextInput(attrs={'class': 'form-control'}),
            'encargado': forms.Select(attrs={'class': 'form-select'}),
        }

class BoletoForm(forms.ModelForm):
    class Meta:
        model = Boleto
        fields = '__all__'
        widgets = {
            'tipo': forms.TextInput(attrs={'class': 'form-control'}),
            'precio': forms.NumberInput(attrs={'class': 'form-control'}),
            'fecha_compra': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'metodo_pago': forms.TextInput(attrs={'class': 'form-control'}),
            'cliente': forms.Select(attrs={'class': 'form-select'}),
            'juego': forms.Select(attrs={'class': 'form-select'}),
        }