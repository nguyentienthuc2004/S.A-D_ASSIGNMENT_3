from django.db import models

from store.models.customer.address import Address


class Supplier(models.Model):
    id = models.AutoField(primary_key=True, db_column='ID')
    address = models.ForeignKey(Address, on_delete=models.PROTECT, db_column='AddressID', related_name='suppliers')
    name = models.CharField(max_length=255, null=True, blank=True, db_column='Name')
    email = models.CharField(max_length=255, null=True, blank=True, db_column='Email')
    phone = models.CharField(max_length=255, null=True, blank=True, db_column='Phone')

    class Meta:
        managed = True
        db_table = 'Supplier'
