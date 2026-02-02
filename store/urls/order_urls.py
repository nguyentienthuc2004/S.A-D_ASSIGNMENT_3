
from django.urls import path
from store.controllers.orderController.OrderController import OrderController
urlpatterns = [
  path('pay',OrderController.pay, name='pay'),
  path('success',OrderController.success, name='success'),
  path('detail',OrderController.detail, name='order_detail'),
]
