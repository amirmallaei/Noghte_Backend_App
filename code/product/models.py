from django.contrib.auth import get_user_model
from django.db import models
import uuid
import secrets
# Create your models here.
User = get_user_model()

def generate_category_id():
    return f"{secrets.randbelow(100_000_000):08d}"


class Category(models.Model):
    """Category of Products"""
    id = models.CharField(
        primary_key=True,
        max_length=8,
        default=generate_category_id,
        editable=False
    )
    title_fa = models.CharField(max_length=150)
    title_en = models.CharField(max_length=150)
    image  = models.ImageField(upload_to="./static/category/")
    is_enable = models.BooleanField(default=True)
    date_created = models.DateTimeField(auto_now_add=True)
    created_by = models.ForeignKey(User, on_delete=models.DO_NOTHING)

    def __str__(self):
        return f"{self.title_fa} / {self.title_en}"


class Product(models.Model):
    """Product Base Models which will keep the product data"""
    id = models.UUIDField(default=uuid.uuid4, primary_key=True, 
                          unique=True,editable=False)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)

    title_fa = models.CharField(max_length=250)
    title_en = models.CharField(max_length=250)
    specification = models.JSONField()
    
    price = models.IntegerField(default=1000)
    off_price = models.IntegerField(blank=True, null=True)

    description = models.TextField(blank=True, null=True)
    count = models.IntegerField(default=0)
    is_enable = models.BooleanField(default=True)
    date_created = models.DateTimeField( auto_now_add=True)
    created_by = models.ForeignKey(User, on_delete=models.DO_NOTHING)

    def __str__(self):
        return f"{self.title_fa} from {self.category}"


class ProductImage(models.Model):
    """Product Images"""
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    image = models.ImageField(upload_to="./static/products/", blank=True, null=True)

    is_enable = models.BooleanField(default=True)
    date_created = models.DateTimeField(auto_now_add=True)
    created_by = models.ForeignKey(User, on_delete=models.DO_NOTHING)

    def __str__(self):
        return f"{self.product}"


class ProductRating(models.Model):

    RATING_CHOICES = (
        (5, "Very Good"),
        (4, "Good"),
        (3, "No Clue"),
        (2, "Not Bad"),
        (1, "Bad"),
    )

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name="ratings"
    )

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="product_ratings"
    )

    rating = models.IntegerField(
        choices=RATING_CHOICES,
        default=3
    )

    date_created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.rating} stars for {self.product.title_en}"
