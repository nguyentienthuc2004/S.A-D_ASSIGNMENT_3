from django.db import models

from store.models.customer.user import User
class Cart(models.Model):
  id2 = models.AutoField(primary_key=True, db_column='ID2')
  user = models.ForeignKey(User, on_delete=models.CASCADE, db_column='UserID2', related_name='carts')
  external_id = models.CharField(max_length=255, db_column='Id')
  created_at = models.DateField(null=True, blank=True, db_column='Created_at')
  is_active = models.BooleanField(db_column='Is_active', default=True)

  class Meta:
    managed = True
    db_table = 'Cart'

  def __str__(self):
    return f'Cart({self.pk})'
  
