from django.db import models

from store.models.order.order import Order


class Refund(models.Model):
    id = models.AutoField(primary_key=True, db_column='ID')
    order = models.ForeignKey(Order, on_delete=models.CASCADE, db_column='OrderID', related_name='refunds')
    refund_amount = models.FloatField(db_column='Refund_amount')
    reason = models.CharField(max_length=255, null=True, blank=True, db_column='Reason')
    created_at = models.DateField(null=True, blank=True, db_column='Created_at')
    status = models.CharField(max_length=255, null=True, blank=True, db_column='Status')

    class Meta:
        managed = True
        db_table = 'Refund'
