from django.db import models

from store.models.customer.user import User


class Customer(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        primary_key=True,
        db_column='UserID2',
        related_name='customer_profile',
    )
    loyality_point = models.FloatField(null=True, blank=True, db_column='Loyality_point')

    class Meta:
        managed = True
        db_table = 'Customer'

    def __str__(self):
        return f'Customer({self.user_id})'