from django.db import models

from store.models.customer.user import User


class Notification(models.Model):
    id = models.AutoField(primary_key=True, db_column='ID')
    user = models.ForeignKey(User, on_delete=models.CASCADE, db_column='UserID2', related_name='notifications')
    content = models.CharField(max_length=255, null=True, blank=True, db_column='Content')
    is_read = models.BooleanField(db_column='Is_read')
    create_at = models.DateField(null=True, blank=True, db_column='Create_at')

    class Meta:
        managed = True
        db_table = 'Notification'
