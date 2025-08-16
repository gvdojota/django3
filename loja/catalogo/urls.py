from django.urls import path
from . import views
app_name = "catalogo"

urlpatterns = [
    path ('produtos/', views.lista.produtos, name='lista_produtos')
]