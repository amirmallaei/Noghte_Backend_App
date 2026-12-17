from rest_framework.generics import ListAPIView
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from product.models import Product, Category
from product.v1.serializers import ProductsSerializers, CategorySerializers

# Create your views here.
class ProductsListView(ListAPIView):
    permission_classes = [IsAuthenticated]
    queryset = Product.objects.filter(is_enable=True)
    serializer_class = ProductsSerializers


class CategoryListView(ListAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializers