from django.db import models

from store.models.customer.user import User
from store.models.order.discount import Discount
from store.models.order.order_discount import OrderDiscount


class CustomerDiscount(models.Model):
    id = models.AutoField(primary_key=True, db_column='ID')
    order_discount = models.ForeignKey(OrderDiscount, on_delete=models.CASCADE, db_column='OrderDiscountID', related_name='customer_discounts')
    discount = models.ForeignKey(Discount, on_delete=models.PROTECT, db_column='DiscountID', related_name='customer_discounts')
    user = models.ForeignKey(User, on_delete=models.CASCADE, db_column='UserID2', related_name='customer_discounts')
    expire_date = models.DateField(null=True, blank=True, db_column='Expire_date')
    effective_date = models.DateField(null=True, blank=True, db_column='Effective_date')
    status = models.CharField(max_length=255, null=True, blank=True, db_column='Status')

    class Meta:
        managed = True
        db_table = 'CustomerDiscount'
