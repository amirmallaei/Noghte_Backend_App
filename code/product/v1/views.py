from rest_framework.generics import ListAPIView
from rest_framework.views import APIView

from product.models import Product, Category
from product.v1.serializers import ProductsSerializers, CategorySerializers

# Create your views here.
class ProductsListView(ListAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductsSerializers


class CategoryListView(ListAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializers