from rest_framework import serializers
from src.apps.cats.models import Cat


class CatSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cat
        fields = '__all__'


class CatUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cat
        fields = ['salary']