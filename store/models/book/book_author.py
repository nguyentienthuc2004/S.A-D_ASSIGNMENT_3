from django.db import models

from store.models.book.author import Author
from store.models.book.book import Book


class BookAuthor(models.Model):
    id = models.AutoField(primary_key=True, db_column='ID')
    author = models.ForeignKey(Author, on_delete=models.CASCADE, db_column='AuthorID2', related_name='book_authors')
    book = models.ForeignKey(Book, on_delete=models.CASCADE, db_column='BookID2', related_name='book_authors')
    description = models.CharField(max_length=255, null=True, blank=True, db_column='Description')

    class Meta:
        managed = True
        db_table = 'BookAuthor'
