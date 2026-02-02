from django.db import models

from store.models.customer.user import User


class SearchHistory(models.Model):
    id = models.AutoField(primary_key=True, db_column='ID')
    user = models.ForeignKey(User, on_delete=models.CASCADE, db_column='UserID2', related_name='search_histories')
    keyword = models.CharField(max_length=255, null=True, blank=True, db_column='Keyword')
    created_date = models.DateField(null=True, blank=True, db_column='Created_date')

    class Meta:
        managed = True
        db_table = 'SearchHistory'
