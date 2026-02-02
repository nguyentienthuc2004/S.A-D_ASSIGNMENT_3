from django.db import models

from store.models.book.book import Book
from store.models.book.format import Format


class BookFormat(models.Model):
    id = models.AutoField(primary_key=True, db_column='ID')
    format = models.ForeignKey(Format, on_delete=models.CASCADE, db_column='FormatID', related_name='book_formats')
    book = models.ForeignKey(Book, on_delete=models.CASCADE, db_column='BookID2', related_name='book_formats')
    description = models.CharField(max_length=255, null=True, blank=True, db_column='Description')

    class Meta:
        managed = True
        db_table = 'BookFormat'
