from django.shortcuts import render, get_object_or_404
from django.views.generic import (
    ListView, DetailView, CreateView, UpdateView, DeleteView
)
from django.urls import reverse_lazy

from .models import Mesero, Plato, Comensal, Pedido
from .forms import PedidoForm, MeseroForm

from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from .serializers import MeseroSerializer, PlatoSerializer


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



@api_view(['GET'])
@permission_classes([AllowAny])
def meseros_mayores_view(request):

    queryset = Mesero.objects.filter(
        edad__gt=25
    ).order_by('edad')

    serializers_class = MeseroSerializer(
        queryset,
        many=True
    )

    return Response(
        serializers_class.data,
        status=status.HTTP_200_OK
    )



@api_view(['GET'])
@permission_classes([AllowAny])
def platos_precio_view(request):

    queryset = Plato.objects.filter(
        precio__gte=50
    ).order_by('-precio')

    serializers_class = PlatoSerializer(
        queryset,
        many=True
    )

    return Response(
        serializers_class.data,
        status=status.HTTP_200_OK
    )



class MeseroCreateView(CreateView):

    model = Mesero
    form_class = MeseroForm
    template_name = 'restaurante/mesero_form.html'
    success_url = reverse_lazy('mesero_list')



class MeseroListView(ListView):

    model = Mesero
    template_name = 'restaurante/mesero_list.html'
    context_object_name = 'meseros'

    def get_queryset(self):
        return Mesero.objects.filter(
            nacionalidad__iexact='Peruano'
        ).order_by('id')



class MeseroUpdateView(UpdateView):

    model = Mesero
    form_class = MeseroForm
    template_name = 'restaurante/mesero_form.html'
    success_url = reverse_lazy('mesero_list')



class MeseroDeleteView(DeleteView):

    model = Mesero
    template_name = 'restaurante/mesero_confirm_delete.html'
    success_url = reverse_lazy('mesero_list')



@api_view(['POST'])
@permission_classes([IsAuthenticated])
def mesero_api_view(request):

    if request.method == 'POST':

        serializers_class = MeseroSerializer(
            data=request.data
        )

        if serializers_class.is_valid():

            serializers_class.save()

            return Response(
                serializers_class.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializers_class.errors,
            status=status.HTTP_400_BAD_REQUEST
        )



@api_view(['GET', 'PUT', 'DELETE'])
@permission_classes([IsAuthenticated])
def mesero_details_view(request, pk):

    mesero = get_object_or_404(Mesero, pk=pk)


    if request.method == 'GET':

        serializers_class = MeseroSerializer(mesero)

        return Response(
            serializers_class.data,
            status=status.HTTP_200_OK
        )



    elif request.method == 'PUT':

        serializers_class = MeseroSerializer(
            mesero,
            data=request.data
        )

        if serializers_class.is_valid():

            serializers_class.save()

            return Response(
                serializers_class.data,
                status=status.HTTP_200_OK
            )

        return Response(
            serializers_class.errors,
            status=status.HTTP_400_BAD_REQUEST
        )



    elif request.method == 'DELETE':

        mesero.delete()

        return Response(
            status=status.HTTP_204_NO_CONTENT
        )