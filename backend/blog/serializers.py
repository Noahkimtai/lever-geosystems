from rest_framework import serializers

from .models import Post


class PostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = ['slug', 'title', 'excerpt', 'body', 'published_at']


class PostListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = ['slug', 'title', 'excerpt', 'published_at']
