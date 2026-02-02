from django.db import models


class Role(models.Model):
    id = models.AutoField(primary_key=True, db_column='ID')
    name = models.CharField(max_length=255, null=True, blank=True, db_column='Name')

    class Meta:
        managed = True
        db_table = 'Role'

    def __str__(self):
        return self.name or f'Role({self.pk})'
