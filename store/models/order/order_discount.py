from django.db import models

from store.models.order.order import Order


class OrderDiscount(models.Model):
    id = models.AutoField(primary_key=True, db_column='ID')
    order = models.ForeignKey(Order, on_delete=models.CASCADE, db_column='OrderID', related_name='order_discounts')
    status = models.CharField(max_length=255, null=True, blank=True, db_column='Status')

    class Meta:
        managed = True
        db_table = 'OrderDiscount'
