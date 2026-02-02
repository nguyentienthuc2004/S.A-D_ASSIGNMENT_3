from django.db import models

from store.models.book.book import Book
from store.models.staff.import_invoice import ImportInvoice


class InvoiceItem(models.Model):
    id = models.AutoField(primary_key=True, db_column='ID')
    book = models.ForeignKey(Book, on_delete=models.PROTECT, db_column='BookID2', related_name='invoice_items')
    import_invoice = models.ForeignKey(ImportInvoice, on_delete=models.CASCADE, db_column='ImportInvoiceID', related_name='items')
    quantity = models.IntegerField(null=True, blank=True, db_column='Quantity')
    price = models.IntegerField(null=True, blank=True, db_column='Price')

    class Meta:
        managed = True
        db_table = 'InvoiceItem'
