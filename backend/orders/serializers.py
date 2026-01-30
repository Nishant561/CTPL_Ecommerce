from rest_framework import serializers
from .models import Order, OrderItem
from products.serializers import ProductItemSerializer
from products.models import ProductVariant  # for getting variant price
class OrderItemSerializer(serializers.ModelSerializer):
    variant = serializers.PrimaryKeyRelatedField(
        queryset=ProductVariant.objects.all()
    )
    variant_details = ProductItemSerializer(
        source='variant', read_only=True
    )

    class Meta:
        model = OrderItem
        fields = [
            'id',
            'product',
            'variant',
            'variant_details',
            'quantity',
            'price'
        ]
        read_only_fields = ['price']

class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True)
    user_name = serializers.CharField(source='user.username', read_only=True)

    class Meta:
        model = Order
        fields = [
            'id',
            'user',
            'user_name',
            'status',
            'items',
            'created_at',
            'updated_at'
        ]
        read_only_fields = ['user', 'created_at', 'updated_at']

    def create(self, validated_data):
        items_data = validated_data.pop('items')
        user = validated_data.pop('user')

        order = Order.objects.create(user=user, **validated_data)

        for item in items_data:
            variant = item['variant']
            price = variant.price  # 🔐 locked at order time

            OrderItem.objects.create(
                order=order,
                product=variant.product,
                variant=variant,
                quantity=item.get('quantity', 1),
                price=price
            )

        return order
