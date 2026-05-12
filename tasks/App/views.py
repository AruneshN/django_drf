from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.viewsets import ModelViewSet
from rest_framework.response import Response
from .serializers import Productserializer,Studentserializer
from . models import Product,Student
# Create your views here.

class product_api(APIView):
    def get(self,request):
        product=Product.objects.all()
        serializer=Productserializer(product,many=True)
        return Response(serializer.data)
    def post(self,request):
        serializer=Productserializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.error)


class student_api(ModelViewSet):
    queryset=Student.objects.all()
    serializer_class=Studentserializer


