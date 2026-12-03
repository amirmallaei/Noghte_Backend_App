
from django import forms
from django.contrib import admin
from django.db.models import Avg, Count
from django.utils.html import format_html

from product.models import Category, Product, ProductImage, ProductRating


# ==========================================
# CATEGORY ADMIN
# ==========================================

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "title_fa",
        "title_en",
        "category_image",
        "is_enable",
        "date_created",
        "created_by",
    )

    search_fields = ("title_fa", "title_en", "id")
    list_filter = ("is_enable", "date_created")
    readonly_fields = ("id", "date_created")

    def category_image(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" width="50" height="50" '
                'style="object-fit:cover;border-radius:8px;" />',
                obj.image.url
            )
        return "-"

    category_image.short_description = "Image"

    def save_model(self, request, obj, form, change):
        if not change:
            obj.created_by = request.user
        super().save_model(request, obj, form, change)


# ==========================================
# PRODUCT IMAGE INLINE
# ==========================================

class ProductImageInline(admin.TabularInline):

    model = ProductImage
    extra = 1

    fields = (
        "image",
        "image_preview",
        "is_enable",
    )

    readonly_fields = ("image_preview",)

    def image_preview(self, obj):
        if obj and obj.image:
            return format_html(
                '<img src="{}" width="75" height="75" '
                'style="object-fit:cover;border-radius:8px;" />',
                obj.image.url
            )
        return "-"

    image_preview.short_description = "Preview"


# ==========================================
# PRODUCT JSON FORM
# ==========================================

class ProductAdminForm(forms.ModelForm):

    specification = forms.JSONField(
        widget=forms.Textarea(attrs={
            "rows": 25,
            "style": (
                "width:100%;"
                "font-family:monospace;"
                "direction:ltr;"
            ),
        })
    )

    class Meta:
        model = Product
        fields = "__all__"


# ==========================================
# PRODUCT ADMIN
# ==========================================

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):

    form = ProductAdminForm
    inlines = [ProductImageInline]

    list_display = (
        "title_fa",
        "title_en",
        "category",
        "price",
        "off_price",
        "count",
        "rating_display",
        "is_enable",
        "date_created",
    )

    list_display_links = ("title_fa",)

    search_fields = (
        "title_fa",
        "title_en",
        "category__title_fa",
        "category__title_en",
    )

    list_filter = (
        "category",
        "is_enable",
        "date_created",
    )

    readonly_fields = (
        "id",
        "date_created",
        "rating_display",
    )

    autocomplete_fields = ("category",)

    list_select_related = ("category",)

    fieldsets = (

        ("اطلاعات محصول", {
            "fields": (
                "id",
                "category",
                "title_fa",
                "title_en",
                "description",
            )
        }),

        ("قیمت و موجودی", {
            "fields": (
                "price",
                "off_price",
                "count",
                "is_enable",
            )
        }),

        ("مشخصات فنی محصول", {
            "fields": (
                "specification",
            ),
            "description": (
                "Enter valid JSON containing the product specifications."
            )
        }),

        ("آمار محصول", {
            "fields": (
                "rating_display",
            )
        }),

        ("اطلاعات سیستمی", {
            "fields": (
                "date_created",
            )
        }),
    )

    def rating_display(self, obj):
        stats = obj.ratings.aggregate(
            average=Avg("rating"),
            total=Count("id")
        )

        average = stats["average"] or 0
        total = stats["total"]

        return f"⭐ {average:.1f} / 5 ({total} ratings)"

    rating_display.short_description = "Rating"

    def save_model(self, request, obj, form, change):
        if not change:
            obj.created_by = request.user

        super().save_model(request, obj, form, change)

    def save_formset(self, request, form, formset, change):
        instances = formset.save(commit=False)

        for obj in instances:
            if not obj.created_by_id:
                obj.created_by = request.user
            obj.save()

        for obj in formset.deleted_objects:
            obj.delete()

        formset.save_m2m()


# ==========================================
# PRODUCT RATING ADMIN
# ==========================================

@admin.register(ProductRating)
class ProductRatingAdmin(admin.ModelAdmin):

    list_display = (
        "product",
        "user",
        "rating",
        "date_created",
    )

    list_filter = (
        "rating",
        "date_created",
    )

    search_fields = (
        "product__title_en",
        "product__title_fa",
        "user__username",
    )

    readonly_fields = ("date_created",)

    autocomplete_fields = ("product", "user")

    list_select_related = ("product", "user")


# ==========================================
# PRODUCT IMAGE STANDALONE ADMIN
# ==========================================

@admin.register(ProductImage)
class ProductImageAdmin(admin.ModelAdmin):

    list_display = (
        "product",
        "image_preview",
        "is_enable",
        "date_created",
        "created_by",
    )

    list_filter = ("is_enable", "date_created")

    search_fields = (
        "product__title_en",
        "product__title_fa",
    )

    readonly_fields = (
        "image_preview",
        "date_created",
    )

    autocomplete_fields = ("product",)

    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" width="65" height="65" '
                'style="object-fit:cover;border-radius:8px;" />',
                obj.image.url
            )
        return "-"

    image_preview.short_description = "Preview"

    def save_model(self, request, obj, form, change):
        if not change:
            obj.created_by = request.user
        super().save_model(request, obj, form, change)
