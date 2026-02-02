from django.db import models
from .cart import Cart

from store.models.book.book import Book
# Create your models here.
class CartItem(models.Model):
  id = models.AutoField(primary_key=True, db_column='ID')
  cart = models.ForeignKey(Cart, on_delete=models.CASCADE, db_column='CartID2', related_name='items')
  book = models.ForeignKey(Book, on_delete=models.CASCADE, db_column='BookID2', related_name='cart_items')
  quantity = models.IntegerField(null=True, blank=True, db_column='Quantity')
  
  class Meta: 
    managed = True
    db_table = 'CartItem'
  
  def __str__(self):
    return f'{self.quantity} of {self.book_id} in cart {self.cart_id}'
  @property
  def total_price(self):
    return (self.quantity or 0) * (self.book.price or 0)