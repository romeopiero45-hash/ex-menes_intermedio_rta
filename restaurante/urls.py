from django.urls import path
from . import views

urlpatterns = [

    path(
        'pedidos/estadisticas/',
        views.estadisticas_pedidos,
        name='estadisticas_pedidos'
    ),

]