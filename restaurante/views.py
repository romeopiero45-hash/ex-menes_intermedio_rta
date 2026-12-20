from django.shortcuts import render
from django.views.generic import ListView
from .models import Mesero, Plato, Comensal, Pedido
from django.views.generic import ListView, DetailView


# a) Consultas mediante ORM

def estadisticas_pedidos(request):

    platos = Plato.objects.filter(
        precio__gt=20
    ).order_by('-precio')

    pedidos_peruanos = Pedido.objects.filter(
        mesero__nacionalidad='Peruano'
    )

    total_pedidos = Pedido.objects.count()

    total_peruanos = pedidos_peruanos.count()

    contexto = {
        'platos': platos,
        'pedidos_peruanos': pedidos_peruanos,
        'total_pedidos': total_pedidos,
        'total_peruanos': total_peruanos,
    }

    return render(
        request,
        'restaurante/estadisticas_pedidos.html',
        contexto
    )




class PedidoListView(ListView):

    model = Pedido
    template_name = 'restaurante/pedido_list.html'
    context_object_name = 'pedidos'
    ordering = ['-fecha', '-id']



class PedidoDetailView(DetailView):

    model = Pedido
    template_name = 'restaurante/pedido_detail.html'
    context_object_name = 'pedido'