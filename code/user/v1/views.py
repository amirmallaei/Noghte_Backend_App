from rest_framework.generics import CreateAPIView
from rest_framework.views import APIView

from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from rest_framework.authtoken.models import Token
from rest_framework import status
from django.contrib.auth import get_user_model, authenticate

from user.v1.serializers import UserSerializer

User = get_user_model()


class CreateUserAPIView(CreateAPIView):
    permission_classes = [AllowAny]
    serializer_class = UserSerializer