from django.shortcuts import render
from django.views.generic import ListView, DetailView, CreateView
from django.urls import reverse_lazy
from .models import Mesero, Plato, Comensal, Pedido
from .forms import PedidoForm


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



class PedidoCreateView(CreateView):

    model = Pedido

    form_class = PedidoForm

    template_name = 'restaurante/pedido_form.html'

    success_url = reverse_lazy('pedido_list')