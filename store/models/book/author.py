from django.db import models


class Author(models.Model):
    id2 = models.AutoField(primary_key=True, db_column='ID2')
    external_id = models.CharField(max_length=255, null=True, blank=True, db_column='Id')
    name = models.CharField(max_length=255, null=True, blank=True, db_column='Name')
    email = models.CharField(max_length=255, null=True, blank=True, db_column='Email')
    ngay_sinh = models.DateField(null=True, blank=True, db_column='Ngay_sinh')

    class Meta:
        managed = True
        db_table = 'Author'

    def __str__(self):
        return self.name or f'Author({self.pk})'
