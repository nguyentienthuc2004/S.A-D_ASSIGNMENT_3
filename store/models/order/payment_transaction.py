from django.db import models


class PaymentTransaction(models.Model):
    id = models.AutoField(primary_key=True, db_column='ID')
    transaction_code = models.FloatField(db_column='Transaction_code')
    amount = models.FloatField(db_column='Amount')
    created_at = models.DateField(null=True, blank=True, db_column='Created_at')

    class Meta:
        managed = True
        db_table = 'PaymentTransaction'
