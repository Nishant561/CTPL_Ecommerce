from django.contrib import admin
from .models import Product, ProductVariant, Category

# ---- Inline admin for Product Variants ----
class ProductVariantInline(admin.TabularInline):
    model = ProductVariant
    extra = 1  # shows one empty variant form by default
    fields = ['size', 'color','color_code', 'price', 'stock', 'image']  # include image here
    readonly_fields = ['color_code']  # keep empty if all fields are editable

# ---- Product admin ----
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'created_at']  # show these in list view
    search_fields = ['name', 'category__name']         # searchable fields
    list_filter = ['category']                         # filter sidebar
    inlines = [ProductVariantInline]                  # attach variants inline

# ---- Category admin ----
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name']
    search_fields = ['name']
