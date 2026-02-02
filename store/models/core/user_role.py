from django.db import models

from store.models.core.role import Role
from store.models.customer.user import User


class UserRole(models.Model):
    id = models.AutoField(primary_key=True, db_column='ID')
    role = models.ForeignKey(Role, on_delete=models.CASCADE, db_column='RoleID', related_name='user_roles')
    user = models.ForeignKey(User, on_delete=models.CASCADE, db_column='UserID2', related_name='user_roles')
    status = models.CharField(max_length=255, null=True, blank=True, db_column='Status')

    class Meta:
        managed = True
        db_table = 'UserRole'
