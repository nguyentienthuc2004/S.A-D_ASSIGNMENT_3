from django.db import models

from store.models.core.permission import Permission
from store.models.core.role import Role


class RolePermission(models.Model):
    id = models.AutoField(primary_key=True, db_column='ID')
    permission = models.ForeignKey(Permission, on_delete=models.CASCADE, db_column='PermissionID', related_name='role_permissions')
    role = models.ForeignKey(Role, on_delete=models.CASCADE, db_column='RoleID', related_name='role_permissions')
    status = models.CharField(max_length=255, null=True, blank=True, db_column='Status')

    class Meta:
        managed = True
        db_table = 'RolePermission'
