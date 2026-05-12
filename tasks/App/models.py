from django.db import models
from django.utils import timezone
# Create your models here.


class Product(models.Model):
    created_at=models.DateField(auto_now_add=True)
    name=models.CharField(max_length=120,blank=False)
    price=models.DecimalField(max_digits=12,decimal_places=2)
    stock=models.DecimalField(max_digits=12,decimal_places=2)


    def __str__(self):
        return self.name
    

'''
Models:
Student
name
roll_number (unique)
class_name
age
created_at


'''

class Student(models.Model):
    name=models.CharField(max_length=120)
    roll_number=models.CharField(max_length=10,unique=True)
    class_name=models.CharField(max_length=10)
    age=models.IntegerField()
    created_at=models.DateField(auto_now_add=True)

    def __str__(self):
        return self.name
    