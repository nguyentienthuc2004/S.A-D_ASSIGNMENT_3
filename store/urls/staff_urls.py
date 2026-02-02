
from django.urls import path
from store.controllers.staffController.StaffController import StaffController
urlpatterns = [
    path('suppliers/', StaffController.get_list_suppliers, name='list_suppliers'),
    path('suppliers/<int:id>/', StaffController.get_supplier_id, name='supplier_detail'),
]
