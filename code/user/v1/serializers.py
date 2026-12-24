from django.contrib.auth import get_user_model

from rest_framework import serializers
from rest_framework.validators import ValidationError


from tasks.sendmail import send_activation_email

from random import randint

User = get_user_model()

class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(
        write_only=True,
        min_length=5
    )
    email = serializers.EmailField()
    class Meta:
        model = User
        fields = ['phone_number', 'password', "email"]


    def create(self, validated_data):
        otp = randint(100000,999999)
        send_activation_email(validated_data.get("email"), str(otp))
        return User.objects.create_user(**validated_data)

    def validate(self, attrs):
        password = attrs.get("password")
        if "@" not in password:
            raise ValidationError({
                "password": "There must be an @ inside your password"
            })
        return attrs

