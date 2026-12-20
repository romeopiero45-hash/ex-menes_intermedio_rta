from django.shortcuts import render
from .models import Mesero, Plato, Comensal, Pedido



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