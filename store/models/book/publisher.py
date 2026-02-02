from django.db import models

from store.models.customer.address import Address


class Publisher(models.Model):
    id = models.AutoField(primary_key=True, db_column='ID')
    address = models.ForeignKey(Address, on_delete=models.PROTECT, db_column='AddressID', related_name='publishers')
    name = models.CharField(max_length=255, null=True, blank=True, db_column='Name')
    email = models.CharField(max_length=255, null=True, blank=True, db_column='Email')
    ngay_sinh = models.DateField(null=True, blank=True, db_column='Ngay_sinh')

    class Meta:
        managed = True
        db_table = 'Publisher'

    def __str__(self):
        return self.name or f'Publisher({self.pk})'
