from rest_framework import serializers

from product.models import Product, Category

class CategorySerializers(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["title_fa", "title_en"]


class ProductsSerializers(serializers.ModelSerializer):
    category = CategorySerializers(read_only=True)
    is_finishing = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = ["title_fa", "title_en", "price", "off_price",
                  "is_enable", "category", "is_finishing"]
        # fields = "__all__"
        # exclude = ["created_by", "date_created", "specification" ]

    def get_is_finishing(self, obj):
        if obj.count <=2:
            return f"only {obj.count} Remains"
        return False