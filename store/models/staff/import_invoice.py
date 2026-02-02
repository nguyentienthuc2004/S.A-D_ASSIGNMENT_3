from django.db import models

from store.models.customer.user import User
from store.models.staff.supplier import Supplier


class ImportInvoice(models.Model):
    id = models.AutoField(primary_key=True, db_column='ID')
    user = models.ForeignKey(User, on_delete=models.PROTECT, db_column='UserID2', related_name='import_invoices')
    supplier = models.ForeignKey(Supplier, on_delete=models.PROTECT, db_column='SupplierID', related_name='import_invoices')
    total_amount = models.FloatField(db_column='Total_amount')
    created_at = models.DateField(null=True, blank=True, db_column='Created_at')

    class Meta:
        managed = True
        db_table = 'ImportInvoice'
