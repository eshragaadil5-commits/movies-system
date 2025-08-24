from rest_framework import serializers
from .models import User

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'role']

    def validate(self, data):
        
        if data['username'] == data['password']:
            raise serializers.ValidationError("Username and password cannot be the same.")
        return data
    
    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password'],
            role=validated_data['role']
        )
        
        return user
    

class UserRegisterSerializer(serializers.ModelSerializer):
        class Meta:
            model = User
            fields = ['id', 'username', 'email']

class UserSerializerNoId(serializers.ModelSerializer):
        class Meta:
            model = User
            fields = ['username', 'email']
