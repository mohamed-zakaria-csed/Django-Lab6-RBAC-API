from rest_framework import serializers
from .models import CustomUser, Item

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = ['id', 'username', 'email', 'role', 'password']
        extra_kwargs = {'password': {'write_only': True, 'required': True}}
    
    def create(self, validated_data):
        user = CustomUser.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email', ''),
            password=validated_data['password'],
            role=validated_data.get('role', CustomUser.ROLE_CUSTOMER)    
        )
        return user

class ItemSerializer(serializers.ModelSerializer):
    seller_username = serializers.CharField(source='seller.username', read_only=True)

    class Meta:
        model = Item
        fields = ['id', 'name', 'description', 'price', 'is_available', 'seller', 'seller_username', 'created_at']
        read_only_fields = ['seller']