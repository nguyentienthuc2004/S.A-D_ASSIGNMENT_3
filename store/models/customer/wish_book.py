from django.db import models

from store.models.customer.user import User


class WishBook(models.Model):
    id = models.AutoField(primary_key=True, db_column='ID')
    user = models.ForeignKey(User, on_delete=models.CASCADE, db_column='UserID2', related_name='wish_books')
    created_at = models.DateField(null=True, blank=True, db_column='Created_at')

    class Meta:
        managed = True
        db_table = 'WishBook'
