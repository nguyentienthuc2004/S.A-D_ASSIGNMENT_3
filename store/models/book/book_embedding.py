from django.db import models


class BookEmbedding(models.Model):
    id = models.AutoField(primary_key=True, db_column='ID')
    embedding_vector = models.IntegerField(null=True, blank=True, db_column='Embedding_vector')
    raw = models.CharField(max_length=255, null=True, blank=True, db_column='Raw')

    class Meta:
        managed = True
        db_table = 'BookEmbedding'
