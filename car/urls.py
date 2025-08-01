from django.urls import path

from .views import get_car, create_car

urlpatterns=[
    path('',get_car,name='list-car'),
    path('create/',create_car,name="create-car"),
    # path('detail/<int:pk>/',detail_product,name="detail"),
    # path('update/<int:pk>/',update_product,name="update"),
    # path('delete/<int:pk>/',delete_product,name="delete"),
]