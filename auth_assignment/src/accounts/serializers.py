from rest_framework import serializers
from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from .models import Resource, Action, UserAccessRule

User = get_user_model()

class UserRegisterSerializer(serializers.ModelSerializer):
    password_repeat = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['email', 'password', 'password_repeat', 'first_name', 'last_name', 'patronymic']
        extra_kwargs = {
            'password': {'write_only': True}
        }

    def validate(self, data):
        if data['password'] != data['password_repeat']:
            raise serializers.ValidationError({"password_repeat": "Passwords don't match."})
        validate_password(data['password'])
        return data

    def create(self, validated_data):
        validated_data.pop('password_repeat')
        user = User.objects.create_user(**validated_data)
        return user

class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['email', 'first_name', 'last_name', 'patronymic', 'is_active', 'is_admin']
        read_only_fields = ['email', 'is_active', 'is_admin']

class ResourceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Resource
        fields = ['name']

class ActionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Action
        fields = ['name']

class UserAccessRuleSerializer(serializers.ModelSerializer):
    resource = serializers.SlugRelatedField(slug_field='name', queryset=Resource.objects.all())
    action = serializers.SlugRelatedField(slug_field='name', queryset=Action.objects.all())

    class Meta:
        model = UserAccessRule
        fields = ['id', 'user', 'resource', 'action']
        read_only_fields = ['user']
