
from django.urls import path
from store.controllers.userController.UserController import UserController
urlpatterns = [
    path('register/',UserController.register, name ='register'),
    path('login/',UserController.login, name ='login'),
    path('logout/',UserController.logout, name ='logout'),
]
