from rest_framework import serializers
from .models import Category, Product, ProductVariant


# Color mapping
COLOR_CODES = {
    "red": "#FF0000",
    "black": "#000000",
    "white": "#FFFFFF",
    "blue": "#0000FF",
    "green": "#00FF00",
    # add more colors as needed
}

# ---- CATEGORY ----
class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name']


# ---- PRODUCT VARIANT (ITEM) ----
class ProductItemSerializer(serializers.ModelSerializer):
    id = serializers.CharField(source='pk', read_only=True)  # read-only for GET responses

    class Meta:
        model = ProductVariant
        fields = ['id', 'size', 'color','color_code', 'price', 'stock', 'image']
        # image is writable now, can upload per variant


# ---- PRODUCT ----
class ProductSerializer(serializers.ModelSerializer):
    title = serializers.CharField(source='name')
    
    # POST: use PK of category
    category = serializers.PrimaryKeyRelatedField(queryset=Category.objects.all())
    # GET: show category name
    category_name = serializers.CharField(source='category.name', read_only=True)

    # Nested variants, writable
    items = ProductItemSerializer(source='variants', many=True)

    # Main product image (optional)
    image = serializers.ImageField(required=False, allow_null=True)

    # Rating for display
    rating = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = [
            'id',
            'title',
            'description',
            'category',
            'category_name',
            'image',    # main product image
            'rating',
            'items'     # nested variants
        ]

    def get_rating(self, obj):
        return {
            "rate": 4.2,
            "count": 120
        }

    # Create product along with nested variants
    def create(self, validated_data):
        variants_data = validated_data.pop('variants', [])
        product = Product.objects.create(**validated_data)

        # Create each variant (with its own image)
        for variant_data in variants_data:
            color = variant_data.get('color', '').lower()
            # Assign color_code automatically if color exists in dictionary
            variant_data['color_code'] = COLOR_CODES.get(color, None)
            ProductVariant.objects.create(product=product, **variant_data)

        return product

    # Update method (optional) if you want to support updating product & variants
    def update(self, instance, validated_data):
        variants_data = validated_data.pop('variants', [])

        # Update main product fields
        instance.name = validated_data.get('name', instance.name)
        instance.description = validated_data.get('description', instance.description)
        instance.category = validated_data.get('category', instance.category)
        instance.image = validated_data.get('image', instance.image)
        instance.save()

        # Update variants (simple approach: delete old, create new)
        if variants_data:
            instance.variants.all().delete()
            for variant_data in variants_data:
                color = variant_data.get('color', '').lower()
                variant_data['color_code'] = COLOR_CODES.get(color, None)
                ProductVariant.objects.create(product=instance, **variant_data)

        return instance
