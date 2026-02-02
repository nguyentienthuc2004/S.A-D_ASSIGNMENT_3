from django.db import models

from store.models.book.book import Book
from store.models.order.order import Order


class OrderItem(models.Model):
    id = models.AutoField(primary_key=True, db_column='ID')
    book = models.ForeignKey(Book, on_delete=models.PROTECT, db_column='BookID2', related_name='order_items')
    order = models.ForeignKey(Order, on_delete=models.CASCADE, db_column='OrderID', related_name='items')
    quantity = models.IntegerField(null=True, blank=True, db_column='Quantity')
    price = models.FloatField(db_column='Price')

    class Meta:
        managed = True
        db_table = 'OrderItem'
