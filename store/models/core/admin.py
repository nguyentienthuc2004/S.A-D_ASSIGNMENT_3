from django.db import models

from store.models.customer.user import User


class Admin(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        primary_key=True,
        db_column='UserID2',
        related_name='admin_profile',
    )
    status = models.CharField(max_length=255, null=True, blank=True, db_column='Status')

    class Meta:
        managed = True
        db_table = 'Admin'
