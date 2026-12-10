from django.urls import path

from product.v1.views import ProductsListView, CategoryListView

urlpatterns = [
    path("list/", ProductsListView.as_view(), name="products_list" ),
    path("categories/", CategoryListView.as_view(), name="categories" )

]
