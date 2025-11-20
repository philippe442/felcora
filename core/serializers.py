from rest_framework import serializers
from .models import NFCTag, Space

class NFCTagSerializer(serializers.ModelSerializer):
    class Meta:
        model = NFCTag
        fields = ['id', 'uid', 'name', 'description', 'support_type', 'is_for_sale', 'price', 'created_at']
        read_only_fields = ['id', 'created_at', 'owner']

class SpaceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Space
        fields = ['id', 'name', 'tags']
        read_only_fields = ['id', 'owner']
