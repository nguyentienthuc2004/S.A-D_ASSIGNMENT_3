from django.db import models

from store.models.book.book_embedding import BookEmbedding
from store.models.book.category import Category
from store.models.book.publisher import Publisher


class Book(models.Model):
    id2 = models.AutoField(primary_key=True, db_column='ID2')
    book_embedding = models.ForeignKey(BookEmbedding, on_delete=models.PROTECT, db_column='BookEmbeddingID', related_name='books')
    publisher = models.ForeignKey(Publisher, on_delete=models.PROTECT, db_column='PublisherID', related_name='books')
    category = models.ForeignKey(Category, on_delete=models.PROTECT, db_column='CategoryID', related_name='books')

    external_id = models.CharField(max_length=255, null=True, blank=True, db_column='Id')
    title = models.CharField(max_length=255, null=True, blank=True, db_column='Title')
    price = models.FloatField(null=True, blank=True, db_column='Price')
    stock = models.IntegerField(db_column='Stock')
    description = models.TextField(null=True, blank=True, db_column='Description')

    class Meta:
        managed = True
        db_table = 'Book'

    @property
    def cover_url(self) -> str:
        for img in self.images.all():
            url = (img.image_urls or '').strip()
            if url:
                return url
        return ''

    @property
    def authors_display(self) -> str:
        names = []
        for ba in self.book_authors.select_related('author').all():
            if not ba.author_id:
                continue
            name = (ba.author.name or '').strip()
            if name:
                names.append(name)
        names = list(dict.fromkeys(names))
        return ', '.join(names) if names else 'Đang cập nhật'

    def __str__(self):
        return self.title or f'Book({self.pk})'
