from django.db import models


class Banner(models.Model):
    id = models.AutoField(primary_key=True, db_column='ID')
    image_url = models.CharField(max_length=255, null=True, blank=True, db_column='Image_url')
    position = models.CharField(max_length=255, null=True, blank=True, db_column='Position')

    class Meta:
        managed = True
        db_table = 'Banner'
