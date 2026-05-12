from rest_framework import serializers
from .models import Product,Student



class Productserializer(serializers.ModelSerializer):
    class Meta:
        model=Product
        exclude=["created_at"]



class Studentserializer(serializers.ModelSerializer):
    class Meta:
        model=Student
        fields="__all__"