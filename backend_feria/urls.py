# backend_feria/urls.py
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('app_feria.urls')), # Incluimos las URLs de la app
]