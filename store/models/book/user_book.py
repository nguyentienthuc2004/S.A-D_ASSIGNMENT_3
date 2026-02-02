from django.db import models

from store.models.book.book import Book
from store.models.customer.user import User


class UserActivity(models.Model):
    VIEW = "VIEW"
    CART = "CART"
    PAY = "PAY"

    id = models.AutoField(primary_key=True, db_column='ID')
    book = models.ForeignKey(Book, on_delete=models.CASCADE, db_column='BookID2', related_name='user_activities')
    user = models.ForeignKey(User, on_delete=models.CASCADE, db_column='UserID2', related_name='book_activities')
    activity_type = models.CharField(max_length=255, null=True, blank=True, db_column='Activity_type')
    count = models.IntegerField(db_column='Count', default=0)

    class Meta:
        managed = True
        db_table = 'UserActivity'


# Backwards-compatible alias (some code may import this name)
UserBookActivity = UserActivity
