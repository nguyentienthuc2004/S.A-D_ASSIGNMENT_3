from django.db import models


class ShippingProvider(models.Model):
    id = models.AutoField(primary_key=True, db_column='ID')
    name = models.CharField(max_length=255, null=True, blank=True, db_column='Name')
    hotline = models.CharField(max_length=255, null=True, blank=True, db_column='Hotline')

    class Meta:
        managed = True
        db_table = 'ShippingProvider'
