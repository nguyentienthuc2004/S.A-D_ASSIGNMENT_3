from django.db import models

from store.models.book.book import Book
from store.models.customer.user import User


class Rating(models.Model):
    id = models.AutoField(primary_key=True, db_column='ID')
    book = models.ForeignKey(Book, on_delete=models.CASCADE, db_column='BookID2', related_name='ratings')
    user = models.ForeignKey(User, on_delete=models.CASCADE, db_column='UserID2', related_name='ratings')
    score = models.FloatField(db_column='Score')

    class Meta:
        managed = True
        db_table = 'Rating'

    def __str__(self):
        return f'Rating({self.score})'