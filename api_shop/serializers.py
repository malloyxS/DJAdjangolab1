from rest_framework import serializers

from hello.forms import ClothesForm
from hello.models import Category, Clothes, Collection, Order, OrderItem

# Поля из hello/forms.py
CLOTHES_FIELDS = list(ClothesForm.Meta.fields)


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'description']


class CollectionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Collection
        fields = ['id', 'name', 'description']


class ClothesSerializer(serializers.ModelSerializer):
    """Те же поля, что в ClothesForm + id и create_date из модели."""

    class Meta:
        model = Clothes
        fields = ['id', 'create_date', *CLOTHES_FIELDS]
        read_only_fields = ['id', 'create_date']


class OrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = ['id', 'user', 'status', 'total_price', 'created_at']
        read_only_fields = ['created_at']


class OrderItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderItem
        fields = ['id', 'order', 'product', 'quantity', 'price']
