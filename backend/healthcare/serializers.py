from rest_framework import serializers
from .models import HealthCategory, HealthArticle


class HealthCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = HealthCategory
        fields = ["id", "name", "description"]


class HealthArticleSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source="category.name", read_only=True)

    class Meta:
        model = HealthArticle
        fields = [
            "id",
            "category",
            "category_name",
            "title",
            "content",
            "source_url",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["created_at", "updated_at"]