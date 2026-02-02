
from django.db import models


class Address(models.Model):
    id = models.AutoField(primary_key=True, db_column='ID')
    number_home = models.CharField(max_length=255, null=True, blank=True, db_column='Number_home')
    street = models.CharField(max_length=255, null=True, blank=True, db_column='Street')
    city = models.CharField(max_length=255, null=True, blank=True, db_column='City')

    class Meta:
        managed = True
        db_table = 'Address'

    def __str__(self):
        parts = [self.number_home, self.street, self.city]
        return ', '.join([p for p in parts if p])