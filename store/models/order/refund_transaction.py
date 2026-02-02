from django.db import models

from store.models.order.refund import Refund


class RefundTransaction(models.Model):
    id = models.AutoField(primary_key=True, db_column='ID')
    refund = models.ForeignKey(Refund, on_delete=models.CASCADE, db_column='RefundID', related_name='transactions')
    transaction_code = models.CharField(max_length=255, null=True, blank=True, db_column='Transaction_code')
    amount = models.FloatField(db_column='Amount')
    created_at = models.DateField(null=True, blank=True, db_column='Created_at')

    class Meta:
        managed = True
        db_table = 'RefundTransaction'
