from django.db import models

from store.models.book.author import Author
from store.models.content.article_category import ArticleCategory


class Article(models.Model):
    id = models.AutoField(primary_key=True, db_column='ID')
    article_category = models.ForeignKey(ArticleCategory, on_delete=models.PROTECT, db_column='ArticleCategoryID', related_name='articles')
    author = models.ForeignKey(Author, on_delete=models.PROTECT, db_column='AuthorID2', related_name='articles')
    title = models.CharField(max_length=255, null=True, blank=True, db_column='Title')
    summary = models.CharField(max_length=255, null=True, blank=True, db_column='Summary')
    content = models.CharField(max_length=255, null=True, blank=True, db_column='Content')
    thumbnail = models.CharField(max_length=255, null=True, blank=True, db_column='Thumbnail')

    class Meta:
        managed = True
        db_table = 'Article'
