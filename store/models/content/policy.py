from django.db import models


class Policy(models.Model):
    id = models.AutoField(primary_key=True, db_column='ID')
    title = models.CharField(max_length=255, null=True, blank=True, db_column='Title')
    content = models.CharField(max_length=255, null=True, blank=True, db_column='Content')

    class Meta:
        managed = True
        db_table = 'Policy'
