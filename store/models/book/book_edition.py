from django.db import models

from store.models.book.book import Book


class BookEdition(models.Model):
    id = models.AutoField(primary_key=True, db_column='ID')
    book = models.ForeignKey(Book, on_delete=models.CASCADE, db_column='BookID2', related_name='editions')
    edition_number = models.IntegerField(db_column='Edition_number')
    publisher_year = models.DateField(null=True, blank=True, db_column='Publisher_year')

    class Meta:
        managed = True
        db_table = 'BookEdition'
