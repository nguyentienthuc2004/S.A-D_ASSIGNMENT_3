from django.db import models

from store.models.customer.user import User
from store.models.order.payment import Payment
from store.models.order.payment_transaction import PaymentTransaction
from store.models.order.shipping import ShippingMethod
from store.models.order.shipping_provider import ShippingProvider


class Order(models.Model):
    id = models.AutoField(primary_key=True, db_column='ID')
    shipping_provider = models.ForeignKey(ShippingProvider, on_delete=models.PROTECT, db_column='ShippingProviderID', related_name='orders')
    payment_transaction = models.ForeignKey(PaymentTransaction, on_delete=models.PROTECT, db_column='PaymentTransactionID', related_name='orders')
    user = models.ForeignKey(User, on_delete=models.CASCADE, db_column='UserID2', related_name='orders')
    payment = models.ForeignKey(Payment, on_delete=models.PROTECT, db_column='PaymentID', related_name='orders')
    shipping_method = models.ForeignKey(ShippingMethod, on_delete=models.PROTECT, db_column='ShippingMethodID2', related_name='orders')
    total_price = models.FloatField(db_column='Total_price')
    class Meta:
        managed = True
        db_table = 'Order'