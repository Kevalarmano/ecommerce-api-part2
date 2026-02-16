from rest_framework.permissions import BasePermission, SAFE_METHODS
from .models import Store, Product

class IsVendorOwner(BasePermission):
    """
    Only allow the vendor who owns the store (or product's store) to edit it.
    Anyone can read (GET).
    """
    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True

        if isinstance(obj, Store):
            return request.user.is_authenticated and obj.vendor_id == request.user.id

        if isinstance(obj, Product):
            return request.user.is_authenticated and obj.store.vendor_id == request.user.id

        return False
