from django.db import models

from store.models.book.book import Book
from store.models.book.tag import Tag


class BookTag(models.Model):
    id = models.AutoField(primary_key=True, db_column='ID')
    tag = models.ForeignKey(Tag, on_delete=models.CASCADE, db_column='TagID', related_name='book_tags')
    book = models.ForeignKey(Book, on_delete=models.CASCADE, db_column='BookID2', related_name='book_tags')
    description = models.CharField(max_length=255, null=True, blank=True, db_column='Description')

    class Meta:
        managed = True
        db_table = 'BookTag'
