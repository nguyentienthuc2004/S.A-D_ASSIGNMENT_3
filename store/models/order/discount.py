from django.db import models


class Discount(models.Model):
    id = models.AutoField(primary_key=True, db_column='ID')
    code = models.CharField(max_length=255, null=True, blank=True, db_column='Code')
    name = models.CharField(max_length=255, null=True, blank=True, db_column='Name')
    discount_type = models.CharField(max_length=255, null=True, blank=True, db_column='Discount_type')
    discount_value = models.FloatField(db_column='Discount_value')

    class Meta:
        managed = True
        db_table = 'Discount'
