
from django.urls import path
from store.controllers.bookController.BookController import BookController
urlpatterns = [
  path('',BookController.get_list_books, name='list_books'),
  path('detail/<int:id>/',BookController.get_book_id, name='book_detail'),
]
