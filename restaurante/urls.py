from django.urls import path
from . import views

urlpatterns = [


    path(
        '',
        views.PedidoListView.as_view(),
        name='inicio'
    ),


    path(
        'pedidos/estadisticas/',
        views.estadisticas_pedidos,
        name='estadisticas_pedidos'
    ),


    path(
        'pedidos/',
        views.PedidoListView.as_view(),
        name='pedido_list'
    ),


    path(
        'pedidos/<int:pk>/',
        views.PedidoDetailView.as_view(),
        name='pedido_detail'
    ),


    path(
        'pedidos/crear/',
        views.PedidoCreateView.as_view(),
        name='pedido_create'
    ),

]