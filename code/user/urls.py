from django.urls import path

from user.v1.views import CreateUserAPIView

app_name = "user"

urlpatterns = [
    path("create/", CreateUserAPIView.as_view(), name="create"),
  

]
