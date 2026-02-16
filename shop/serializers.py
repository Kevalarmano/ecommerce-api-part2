from rest_framework import serializers
from .models import Store, Product, Review

class StoreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Store
        fields = ["id", "vendor", "name", "description"]
        read_only_fields = ["id", "vendor"]

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ["id", "store", "name", "description", "price"]
        read_only_fields = ["id"]

class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ["id", "product", "buyer", "rating", "comment"]
        read_only_fields = ["id", "buyer"]
