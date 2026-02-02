from django.db import models


class Permission(models.Model):
    id = models.AutoField(primary_key=True, db_column='ID')
    name = models.IntegerField(null=True, blank=True, db_column='Name')

    class Meta:
        managed = True
        db_table = 'Permission'

    def __str__(self):
        return str(self.name) if self.name is not None else f'Permission({self.pk})'
