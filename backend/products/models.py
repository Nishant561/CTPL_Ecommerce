from django.db import models

# ---- COLOR CODES DICTIONARY ----
COLOR_CODES = {
    "red": "#FF0000",
    "black": "#000000",
    "white": "#FFFFFF",
    "blue": "#0000FF",
    "green": "#00FF00",
    # add more colors as needed
}

class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Product(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products')
    rating_rate = models.FloatField(default=0)
    rating_count = models.PositiveIntegerField(default=0)
    
    image = models.ImageField(
        upload_to='products/',
        null=True,
        blank=True
    )

    def __str__(self):
        return self.name

    created_at = models.DateTimeField(auto_now_add=True)
class ProductVariant(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='variants')
    size = models.CharField(max_length=50, blank=True, null=True)
    color = models.CharField(max_length=50, blank=True, null=True)
    color_code = models.CharField(max_length=10, blank=True, null=True)
    
    # <-- FIX HERE
    image = models.ImageField(upload_to='products/variants/', blank=True, null=True)
    
    price = models.FloatField()
    stock = models.PositiveIntegerField(default=0)


    def save(self, *args, **kwargs):
        if self.color and not self.color_code:
            self.color_code = COLOR_CODES.get(self.color.lower(), "#000000")  # default black
        super().save(*args, **kwargs)
        
    def __str__(self):
        return f"{self.product.name} - {self.size}"
