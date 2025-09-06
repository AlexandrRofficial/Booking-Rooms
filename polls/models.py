from django.db import models

class Room(models.Model):
    name = models.CharField(max_length=10, unique=True)
    capacity = models.IntegerField()
    description = models.TextField(blank=True)
    is_available = models.BooleanField(default=True)

class User(models.Model):
    username = models.CharField(max_length=150, unique=True)
    email = models.EmailField(unique=True)
    first_name = models.CharField(max_length=30, blank=True)
    last_name = models.CharField(max_length=30, blank=True)
    is_active = models.BooleanField(default=True)

class Service(models.Model):
    name = models.CharField(max_length=50)
    price = models.DecimalField(max_digits=8, decimal_places=2, default=0.00)