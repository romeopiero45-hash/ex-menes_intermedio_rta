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


    path(
        'api/meseros/mayores/',
        views.meseros_mayores_view,
        name='meseros_mayores'
    ),

    path(
        'api/platos/precio/',
        views.platos_precio_view,
        name='platos_precio'
    ),

    path(
        'meseros/',
        views.MeseroListView.as_view(),
        name='mesero_list'
    ),

    path(
        'meseros/crear/',
        views.MeseroCreateView.as_view(),
        name='mesero_create'
    ),

    path(
        'meseros/<int:pk>/editar/',
        views.MeseroUpdateView.as_view(),
        name='mesero_update'
    ),

    path(
        'meseros/<int:pk>/eliminar/',
        views.MeseroDeleteView.as_view(),
        name='mesero_delete'
    ),

    path(
        'api/meseros/',
        views.mesero_api_view,
        name='mesero_api'
    ),

    path(
        'api/meseros/<int:pk>/',
        views.mesero_details_view,
        name='mesero_details_api'
    ),

]