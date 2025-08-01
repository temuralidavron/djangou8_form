
from django.db import models
from django.db.models import Model


# Create your models here.

class Car(Model):
    title=models.CharField(max_length=100)
    model=models.CharField(max_length=100)
    price=models.PositiveIntegerField()
    description=models.TextField()
    created_at = models.DateTimeField(auto_now=True)
    updated_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    class Meta:
        db_table="car"


