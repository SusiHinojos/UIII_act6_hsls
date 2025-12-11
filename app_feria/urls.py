from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    # Clientes
    path('clientes/', views.ClienteListView.as_view(), name='cliente_list'),
    path('clientes/nuevo/', views.ClienteCreateView.as_view(), name='cliente_create'),
    path('clientes/editar/<int:pk>/', views.ClienteUpdateView.as_view(), name='cliente_update'),
    path('clientes/eliminar/<int:pk>/', views.ClienteDeleteView.as_view(), name='cliente_delete'),

    # Personal
    path('personal/', views.PersonalListView.as_view(), name='personal_list'),
    path('personal/nuevo/', views.PersonalCreateView.as_view(), name='personal_create'),
    path('personal/editar/<int:pk>/', views.PersonalUpdateView.as_view(), name='personal_update'),
    path('personal/eliminar/<int:pk>/', views.PersonalDeleteView.as_view(), name='personal_delete'),

    # Juegos Mecanicos (Atracciones)
    path('juegos/', views.JuegoMecanicoListView.as_view(), name='juego_list'),
    path('juegos/nuevo/', views.JuegoMecanicoCreateView.as_view(), name='juego_create'),
    path('juegos/editar/<int:pk>/', views.JuegoMecanicoUpdateView.as_view(), name='juego_update'),
    path('juegos/eliminar/<int:pk>/', views.JuegoMecanicoDeleteView.as_view(), name='juego_delete'),

    # Puestos (Rest_Tienda)
    path('puestos/', views.PuestoComidaListView.as_view(), name='puesto_list'),
    path('puestos/nuevo/', views.PuestoComidaCreateView.as_view(), name='puesto_create'),
    path('puestos/editar/<int:pk>/', views.PuestoComidaUpdateView.as_view(), name='puesto_update'),
    path('puestos/eliminar/<int:pk>/', views.PuestoComidaDeleteView.as_view(), name='puesto_delete'),

    # Boletos
    path('boletos/', views.BoletoListView.as_view(), name='boleto_list'),
    path('boletos/nuevo/', views.BoletoCreateView.as_view(), name='boleto_create'),
    path('boletos/editar/<int:pk>/', views.BoletoUpdateView.as_view(), name='boleto_update'),
    path('boletos/eliminar/<int:pk>/', views.BoletoDeleteView.as_view(), name='boleto_delete'),
]