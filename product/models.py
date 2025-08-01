from django.db import models
from unicodedata import numeric


# Create your models here.

class Product(models.Model):
    title=models.CharField(max_length=100)
    price=models.PositiveIntegerField()
    description=models.TextField()
    created_at=models.DateTimeField(auto_now=True)
    updated_at=models.DateTimeField(auto_now_add=True)
    quantity=models.DecimalField(max_digits=15,decimal_places=2)


    def __str__(self):
        return self.title
    @property
    def total_sum(self):
        return self.price*self.quantity

    # def save(self):

