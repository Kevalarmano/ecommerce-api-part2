from rest_framework import viewsets, permissions
from rest_framework.exceptions import PermissionDenied

from .models import Store, Product, Review
from .serializers import StoreSerializer, ProductSerializer, ReviewSerializer
from .permissions import IsVendorOwner

class StoreViewSet(viewsets.ModelViewSet):
    serializer_class = StoreSerializer
    queryset = Store.objects.all()

    def get_permissions(self):
        # Auth required before editing resources (POST/PUT/PATCH/DELETE)
        if self.request.method in ["POST", "PUT", "PATCH", "DELETE"]:
            return [permissions.IsAuthenticated(), IsVendorOwner()]
        return [permissions.AllowAny()]

    def get_queryset(self):
        qs = super().get_queryset()
        vendor_id = self.request.query_params.get("vendor")
        if vendor_id:
            qs = qs.filter(vendor_id=vendor_id)
        return qs

    def perform_create(self, serializer):
        # vendor is always the logged-in user (prevents creating stores for other users)
        serializer.save(vendor=self.request.user)

class ProductViewSet(viewsets.ModelViewSet):
    serializer_class = ProductSerializer
    queryset = Product.objects.select_related("store", "store__vendor").all()

    def get_permissions(self):
        if self.request.method in ["POST", "PUT", "PATCH", "DELETE"]:
            return [permissions.IsAuthenticated(), IsVendorOwner()]
        return [permissions.AllowAny()]

    def get_queryset(self):
        qs = super().get_queryset()
        store_id = self.request.query_params.get("store")
        if store_id:
            qs = qs.filter(store_id=store_id)
        return qs

    def perform_create(self, serializer):
        store = serializer.validated_data["store"]
        if store.vendor_id != self.request.user.id:
            raise PermissionDenied("You can only add products to your own store.")
        serializer.save()

class ReviewViewSet(viewsets.ReadOnlyModelViewSet):
    """
    Requirement: vendors should be able to retrieve reviews. :contentReference[oaicite:2]{index=2}
    We'll allow read-only access; you can extend to allow buyers to create reviews if needed.
    """
    serializer_class = ReviewSerializer
    queryset = Review.objects.select_related("product", "buyer", "product__store").all()

    def get_queryset(self):
        qs = super().get_queryset()
        product_id = self.request.query_params.get("product")
        if product_id:
            qs = qs.filter(product_id=product_id)
        return qs
from django.shortcuts import render

def home(request):
    return render(request, "shop/home.html")
