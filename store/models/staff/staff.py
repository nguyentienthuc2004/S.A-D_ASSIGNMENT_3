from django.db import models

from store.models.customer.user import User


class Staff(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        primary_key=True,
        db_column='UserID2',
        related_name='staff_profile',
    )
    hire_date = models.DateField(null=True, blank=True, db_column='Hire_date')
    salary = models.FloatField(null=True, blank=True, db_column='Salary')

    class Meta:
        managed = True
        db_table = 'Staff'