from rest_framework import serializers

from restaurante.models import Mesero, Plato


class MeseroSerializer(serializers.ModelSerializer):

    class Meta:
        model = Mesero
        fields = '__all__'


class PlatoSerializer(serializers.ModelSerializer):

    class Meta:
        model = Plato
        fields = '__all__'