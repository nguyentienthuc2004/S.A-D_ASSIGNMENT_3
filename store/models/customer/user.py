from django.db import models

from store.models.customer.address import Address


class User(models.Model):
    id2 = models.AutoField(primary_key=True, db_column='ID2')
    address = models.ForeignKey(Address, on_delete=models.PROTECT, db_column='AddressID', related_name='users',null=True, blank=True)
    external_id = models.CharField(max_length=255, null=True, blank=True, db_column='Id')
    name = models.CharField(max_length=255, null=True, blank=True, db_column='Name')
    email = models.CharField(max_length=255, null=True, blank=True, db_column='Email')
    password = models.CharField(max_length=255, null=True, blank=True, db_column='Password')

    class Meta:
        managed = True
        db_table = 'User'

    def __str__(self):
        return self.name or f'User({self.pk})'
