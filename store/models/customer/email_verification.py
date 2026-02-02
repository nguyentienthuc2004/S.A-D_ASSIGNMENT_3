from django.db import models

from store.models.customer.user import User


class EmailVerification(models.Model):
    id = models.AutoField(primary_key=True, db_column='ID')
    user = models.ForeignKey(User, on_delete=models.CASCADE, db_column='UserID2', related_name='email_verifications')
    otp_code = models.CharField(max_length=255, null=True, blank=True, db_column='Otp_code')
    description = models.CharField(max_length=255, null=True, blank=True, db_column='Description')
    title = models.CharField(max_length=255, null=True, blank=True, db_column='Title')
    created_at = models.DateField(null=True, blank=True, db_column='Created_at')

    class Meta:
        managed = True
        db_table = 'EmailVerìication'
