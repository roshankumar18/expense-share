from rest_framework import serializers
from django.contrib.auth import authenticate

from users.models import CustomUser

class CustomUserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    token = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = CustomUser
        fields = ["id", "username", "email", "password", "phone_number", "currency", "token"]
    
    def get_token(self,obj):
        from rest_framework_simplejwt.tokens import RefreshToken
        refresh = RefreshToken.for_user(obj)
        return {
            "refresh":str(refresh),
            "access":str(refresh.access_token)
        }

class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only = True)
    token = serializers.SerializerMethodField(read_only= True)

    def get_token(self, obj):
        from rest_framework_simplejwt.tokens import RefreshToken
        refresh = RefreshToken.for_user(obj) 
        return {
            "refresh":str(refresh),
            "access":str(refresh.access_token)
        }

    def validate(self, data):
        user = authenticate(username=data['username'],password= data['password'])
        if user is  None:
            raise serializers.ValidationError("Invalid Credentials")
        if user.is_active is False:
            raise serializers.ValidationError("User is inactive")
        return user

