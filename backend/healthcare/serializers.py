from rest_framework import serializers
from .models import HealthArticle,HealthCategory


class HealthArticleSerializer(serializers.ModelSerializer):

    category_name=serializers.CharField(source="category.name",read_only=True)

    class Meta:
        model = HealthArticle
        fields = '__all__'
        
        read_only_fields = ["created_at", "updated_at"]



class HealthCategorySerializer(serializers.Serializer):
    class Meta:
        model=HealthCategory
        fields=['id','name','description']
