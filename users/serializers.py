from rest_framework import serializers
from .models import User
from .validators import validate_password_strength


class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ('id', 'username', 'password', 'email', 'phone',
                  'date_of_birth', 'created_at', 'updated_at')
        extra_kwargs = {
            'password': {'write_only': True},
        }

    def validate_password(self, value):
        validate_password_strength(value)
        return value

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            password=validated_data['password'],
            email=validated_data.get('email', ''),
            phone=validated_data['phone'],
            date_of_birth=validated_data['date_of_birth']
        )
        return user
