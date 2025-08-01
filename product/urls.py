
from django.urls import path

from .views import get_product, create_product, detail_product, update_product, delete_product

urlpatterns=[
    path('',get_product,name='list'),
    path('create/',create_product,name="create"),
    path('detail/<int:pk>/',detail_product,name="detail"),
    path('update/<int:pk>/',update_product,name="update"),
    path('delete/<int:pk>/',delete_product,name="delete"),
]