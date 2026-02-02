
from django.urls import path
from store.controllers.customerController.CustomerController import CustomerController
urlpatterns = [
    path('add_to_cart',CustomerController.add_to_cart, name='add_to_cart'),
    path('view_cart',CustomerController.view_cart, name='view_cart'),
    path('add_rating',CustomerController.add_rating, name='add_rating'),
]
