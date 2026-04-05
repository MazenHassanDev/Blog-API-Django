from rest_framework import serializers
from .models import Post

class PostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = ['id', 'title', 'content', 'category', 'tags', 'createdAt', 'updatedAt']
        read_only_fields = ['id', 'createdAt', 'updatedAt']

    def validate(self, data):
        if not data.get('title'):
            raise serializers.ValidationError({'title': 'Title is required'})
        
        if not data.get('content'):
            raise serializers.ValidationError({'content': 'Content is required'})
        
        if not data.get('category'):
            raise serializers.ValidationError({'category': 'Category is required'})
        
        return data