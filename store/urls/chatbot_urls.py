from django.urls import path

from store.controllers.chatbotController.ChatbotApiController import ChatbotApiController

urlpatterns = [
    path('ask/', ChatbotApiController.ask, name='chatbot_ask'),
]
