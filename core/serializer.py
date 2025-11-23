from rest_framework import serializers
from .models import Note
from django.contrib.auth import get_user_model

User = get_user_model()



class NoteSerializer(serializers.ModelSerializer):
    owner = serializers.CharField(read_only = True)
    created_at = serializers.DateTimeField(format="%d-%m-%Y", read_only = True)
    class Meta:
        model = Note
        fields = "__all__"




class SignupSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['username', 'password']

    
    def create(self, validated_data):
        user = User(username=validated_data['username'])
        user.set_password(validated_data['password'])
        user.save()
        return user


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)



