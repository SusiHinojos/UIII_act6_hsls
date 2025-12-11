from django.shortcuts import render
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import PuestoComida, JuegoMecanico, Personal, Cliente, Boleto
from .forms import PuestoComidaForm, JuegoMecanicoForm, PersonalForm, ClienteForm, BoletoForm

def home(request):
    return render(request, 'home.html')

# --- CLIENTES ---
class ClienteListView(ListView):
    model = Cliente
    template_name = 'clientes/cliente_list.html'
    context_object_name = 'clientes'

class ClienteCreateView(CreateView):
    model = Cliente
    form_class = ClienteForm
    template_name = 'clientes/cliente_form.html'
    success_url = reverse_lazy('cliente_list')

class ClienteUpdateView(UpdateView):
    model = Cliente
    form_class = ClienteForm
    template_name = 'clientes/cliente_form.html'
    success_url = reverse_lazy('cliente_list')

class ClienteDeleteView(DeleteView):
    model = Cliente
    template_name = 'clientes/cliente_confirm_delete.html'
    success_url = reverse_lazy('cliente_list')

# --- PERSONAL ---
class PersonalListView(ListView):
    model = Personal
    template_name = 'personal/personal_list.html'
    context_object_name = 'personal_list'

class PersonalCreateView(CreateView):
    model = Personal
    form_class = PersonalForm
    template_name = 'personal/personal_form.html'
    success_url = reverse_lazy('personal_list')

class PersonalUpdateView(UpdateView):
    model = Personal
    form_class = PersonalForm
    template_name = 'personal/personal_form.html'
    success_url = reverse_lazy('personal_list')

class PersonalDeleteView(DeleteView):
    model = Personal
    template_name = 'personal/personal_confirm_delete.html'
    success_url = reverse_lazy('personal_list')

# --- JUEGOS MECÁNICOS ---
class JuegoMecanicoListView(ListView):
    model = JuegoMecanico
    template_name = 'juegos/juego_list.html'
    context_object_name = 'juegos'

class JuegoMecanicoCreateView(CreateView):
    model = JuegoMecanico
    form_class = JuegoMecanicoForm
    template_name = 'juegos/juego_form.html'
    success_url = reverse_lazy('juego_list')

class JuegoMecanicoUpdateView(UpdateView):
    model = JuegoMecanico
    form_class = JuegoMecanicoForm
    template_name = 'juegos/juego_form.html'
    success_url = reverse_lazy('juego_list')

class JuegoMecanicoDeleteView(DeleteView):
    model = JuegoMecanico
    template_name = 'juegos/juego_confirm_delete.html'
    success_url = reverse_lazy('juego_list')

# --- PUESTOS COMIDA ---
class PuestoComidaListView(ListView):
    model = PuestoComida
    template_name = 'puestos/puesto_list.html'
    context_object_name = 'puestos'

class PuestoComidaCreateView(CreateView):
    model = PuestoComida
    form_class = PuestoComidaForm
    template_name = 'puestos/puesto_form.html'
    success_url = reverse_lazy('puesto_list')

class PuestoComidaUpdateView(UpdateView):
    model = PuestoComida
    form_class = PuestoComidaForm
    template_name = 'puestos/puesto_form.html'
    success_url = reverse_lazy('puesto_list')

class PuestoComidaDeleteView(DeleteView):
    model = PuestoComida
    template_name = 'puestos/puesto_confirm_delete.html'
    success_url = reverse_lazy('puesto_list')

# --- BOLETOS ---
class BoletoListView(ListView):
    model = Boleto
    template_name = 'boletos/boleto_list.html'
    context_object_name = 'boletos'

class BoletoCreateView(CreateView):
    model = Boleto
    form_class = BoletoForm
    template_name = 'boletos/boleto_form.html'
    success_url = reverse_lazy('boleto_list')

class BoletoUpdateView(UpdateView):
    model = Boleto
    form_class = BoletoForm
    template_name = 'boletos/boleto_form.html'
    success_url = reverse_lazy('boleto_list')

class BoletoDeleteView(DeleteView):
    model = Boleto
    template_name = 'boletos/boleto_confirm_delete.html'
    success_url = reverse_lazy('boleto_list')