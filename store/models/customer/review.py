from django.db import models

from store.models.book.book import Book
from store.models.customer.user import User


class Review(models.Model):
    id = models.AutoField(primary_key=True, db_column='ID')
    user = models.ForeignKey(User, on_delete=models.CASCADE, db_column='UserID2', related_name='reviews')
    book = models.ForeignKey(Book, on_delete=models.CASCADE, db_column='BookID2', related_name='reviews')
    content = models.CharField(max_length=255, null=True, blank=True, db_column='Content')
    created_at = models.DateField(null=True, blank=True, db_column='Created_at')

    class Meta:
        managed = True
        db_table = 'Review'
