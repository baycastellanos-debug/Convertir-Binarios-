# conversor/urls.py (Archivo nuevo)

from django.urls import path
from . import views # Importa las vistas (que crearemos en el paso 5)

urlpatterns = [
    # Cuando alguien visite la página de inicio (''),
    # llama a la función 'convertir_view' que está en views.py
    path('', views.convertir_view, name='convertir'),
]