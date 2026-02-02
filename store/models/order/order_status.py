from django.db import models

from store.models.order.order import Order


class OrderStatus(models.Model):
    id = models.AutoField(primary_key=True, db_column='ID')
    order = models.ForeignKey(Order, on_delete=models.CASCADE, db_column='OrderID', related_name='statuses')
    name = models.CharField(max_length=255, null=True, blank=True, db_column='Name')
    description = models.CharField(max_length=255, null=True, blank=True, db_column='Description')

    class Meta:
        managed = True
        db_table = 'OrderStatus'
