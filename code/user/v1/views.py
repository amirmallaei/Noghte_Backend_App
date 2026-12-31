from django.contrib.auth import authenticate, get_user_model
from django.shortcuts import get_object_or_404

from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.generics import CreateAPIView
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.throttling import UserRateThrottle, ScopedRateThrottle
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken

from config import settings
from user.v1.serializers import UserSerializer

User = get_user_model()

# class LoginRateThrottle(UserRateThrottle):
#     scope = "login"


class CreateUserAPIView(CreateAPIView):
    permission_classes = [AllowAny]
    serializer_class = UserSerializer


class ActiveUserAPIView(APIView):
    def post(self, request):
        email = request.data.get("email")
        token = request.data.get("token")

        if not email or not token:
            return Response(
                {"message": "Email and token are required"},
                status=400
            )

        user = get_object_or_404(User, email=email)

        otp = settings.REDIS_INSTANCE.get(email)

        if not otp:
            return Response(
                {"message": "OTP expired or not found"},
                status=400
            )

        if otp != str(token):
            return Response(
                {"message": "Invalid OTP"},
                status=400
            )

        user.is_active = True
        user.save(update_fields=["is_active"])
        refresh = RefreshToken.for_user(user)
        settings.REDIS_INSTANCE.delete(email)

        return Response(
            {"message": "Account activated successfully",
              'refresh': str(refresh),
              'access': str(refresh.access_token),},
            status=200
        )

class LoginWithPasswordAPIView(APIView):
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = "login"

    def post(self, request):
        phone_number = request.data.get("phone_number")
        password = request.data.get("password")
        if not phone_number or not password:
                    return Response(
                        {"message": "Email and password are required"},
                        status=400
                    )
        
        # user = get_object_or_404(User, phone_number=phone_number)
        # print(user)
        user = authenticate(request, 
                    phone_number=phone_number,
                    password=password
                    )
        if not user:
            return Response(
                            {"message": "Invalid Login"},
                            status=400
                        )
        refresh = RefreshToken.for_user(user)
        
        return Response(
            {   'refresh': str(refresh),
                'access': str(refresh.access_token),},
            status=200
            )
