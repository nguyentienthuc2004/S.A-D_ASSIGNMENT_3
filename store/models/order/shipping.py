from django.db import models


class ShippingMethod(models.Model):
  id2 = models.AutoField(primary_key=True, db_column='ID2')
  external_id = models.CharField(max_length=255, null=True, blank=True, db_column='Id')
  method_name = models.CharField(max_length=255, null=True, blank=True, db_column='Method_name')
  fee = models.FloatField(db_column='Fee')

  class Meta:
    managed = True
    db_table = 'ShippingMethod'


# Backwards-compatible alias (some code imports Shipping)
Shipping = ShippingMethod