"""
URL configuration for bookstore project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from store.controllers.bookController.BookController import BookController
from store.controllers.userController.UserController import UserController
urlpatterns = [
    path('admin/', admin.site.urls),
    path('customer/',include('store.urls.customer_urls')),
    path('user/',include('store.urls.user_urls')),
    path('book/',include('store.urls.book_urls')),
    path('order/',include('store.urls.order_urls')),
    path('staff/',include('store.urls.staff_urls')),
    path('chatbot/', include('store.urls.chatbot_urls')),
    path('', UserController.home, name='home'),
]
