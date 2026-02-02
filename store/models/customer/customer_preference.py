from django.db import models

from store.models.customer.user import User


class CustomerPreference(models.Model):
    id = models.AutoField(primary_key=True, db_column='ID')
    user = models.ForeignKey(User, on_delete=models.CASCADE, db_column='UserID2', related_name='preferences')
    description = models.CharField(max_length=255, null=True, blank=True, db_column='Description')
    type = models.CharField(max_length=255, null=True, blank=True, db_column='Type')
    value = models.CharField(max_length=255, null=True, blank=True, db_column='Value')

    class Meta:
        managed = True
        db_table = 'CustomerPreference'
