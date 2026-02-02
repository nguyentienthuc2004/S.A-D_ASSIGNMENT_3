from django.db import models


class Format(models.Model):
    id = models.AutoField(primary_key=True, db_column='ID')
    type = models.CharField(max_length=255, null=True, blank=True, db_column='Type')

    class Meta:
        managed = True
        db_table = 'Format'

    def __str__(self):
        return self.type or f'Format({self.pk})'
