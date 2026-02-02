from django.db import models
class Payment(models.Model):
    id = models.AutoField(primary_key=True, db_column='ID')
    method_name = models.CharField(max_length=255, null=True, blank=True, db_column='Method_name')
    status = models.CharField(max_length=255, null=True, blank=True, db_column='Status')
    class Meta:
        managed = True
        db_table = 'Payment'