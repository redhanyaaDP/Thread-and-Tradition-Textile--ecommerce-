from django.db import models
from django.contrib.auth.models import User
class Product(models.Model):

    CATEGORY_CHOICES = [
        ('Shirt','Shirt'),
        ('Dhoti','Dhoti'),
        ('Towel','Towel'),
    ]

    name = models.CharField(max_length=200)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    fabric_type = models.CharField(max_length=100)
    material = models.CharField(max_length=100)
    picks = models.IntegerField(null=True, blank=True)
    colors = models.CharField(max_length=200)
    size = models.CharField(max_length=100)
    moq = models.IntegerField()
    description = models.TextField()
    price_per_meter = models.IntegerField(default=0)

    def __str__(self):
        return self.name


class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    items = models.TextField()
    total_price = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, default='Pending')


    def __str__(self):
        return f"Order {self.id} - {self.user.username}"
# Create your models here.
