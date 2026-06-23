from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers
from .models import Profile


class ProfileSerializer(serializers.ModelSerializer):
    user = serializers.HyperlinkedRelatedField(read_only=True, many=False, view_name='user-detail')
    
    url = serializers.HyperlinkedIdentityField(view_name='profile-detail')

    class Meta:
        model = Profile
        fields = ('id', 'user', 'image', 'url')


class UserSerializer(serializers.ModelSerializer):

    password = serializers.CharField(write_only=True, required=False)
    old_password = serializers.CharField(write_only=True, required=False)
    username = serializers.CharField(read_only=True)
    profile = ProfileSerializer(read_only=True)

    class Meta:
        model = User
        fields = (
            'url', 'id', 'username', 'email',
            'first_name', 'last_name',
            'password', 'old_password', 'profile',
        )

    def validate(self, data):
        request = self.context.get('request')
        request_method = request.method if request else None

        password = data.get('password')
        old_password = data.get('old_password')

        if request_method == 'POST':
            # Creating a new user requires a password
            if not password:
                raise serializers.ValidationError({"info": "Please provide a password"})

        elif request_method in ('PUT', 'PATCH'):
            # Updating an existing user only needs old_password
            # if they're actually trying to change the password
            if password and not old_password:
                raise serializers.ValidationError(
                    {"info": "Please provide the old password to set a new password"}
                )

        return data

    def create(self, validated_data):
        password = validated_data.pop('password', None)
        # old_password is irrelevant on create, discard if somehow present
        validated_data.pop('old_password', None)

        user = User(**validated_data)

        if password:
            validate_password(password, user)
            user.set_password(password)

        user.save()
        return user

    def update(self, instance, validated_data):
        password = validated_data.pop('password', None)
        old_password = validated_data.pop('old_password', None)

        if password:
            if not old_password or not instance.check_password(old_password):
                raise serializers.ValidationError({"info": "Old password is incorrect"})
            validate_password(password, instance)
            instance.set_password(password)

        # super().update() already saves the instance internally
        instance = super().update(instance, validated_data)
        return instance