from django.db import models

from store.models.book.book import Book

class BookImage(models.Model):
    id = models.AutoField(primary_key=True, db_column='ID')
    book = models.ForeignKey(Book, on_delete=models.CASCADE, db_column='BookID2', related_name='images')
    image_urls = models.CharField(max_length=255, null=True, blank=True, db_column='Image_urls')

    class Meta:
        managed = True
        db_table = 'BookImage'
