from django.urls import path

from user.v1.views import CreateUserAPIView, ActiveUserAPIView,LoginWithPasswordAPIView

app_name = "user"

urlpatterns = [
    path("create/", CreateUserAPIView.as_view(), name="create"),
    path("activate/", ActiveUserAPIView.as_view(), name="activate" ),
    path("login/", LoginWithPasswordAPIView.as_view(), name="login" ),
  

]
