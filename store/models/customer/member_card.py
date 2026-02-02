from django.db import models

from store.models.customer.user import User


class MemberCard(models.Model):
    id2 = models.AutoField(primary_key=True, db_column='ID2')
    user = models.ForeignKey(User, on_delete=models.CASCADE, db_column='UserID2', related_name='member_cards')
    external_id = models.CharField(max_length=255, null=True, blank=True, db_column='Id')
    issue_date = models.DateField(null=True, blank=True, db_column='Issue_date')
    expire_date = models.DateField(null=True, blank=True, db_column='Expire_date')
    status = models.CharField(max_length=255, null=True, blank=True, db_column='Status')

    class Meta:
        managed = True
        db_table = 'MemberCard'
