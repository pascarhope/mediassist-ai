from rest_framework import generics
from .models import HealthArticle,HealthCategory
from .serializers import HealthArticleSerializer,HealthCategorySerializer


class HealthCategoryListCreateView(generics.ListCreateAPIView):
    queryset=HealthCategory.objects.all().order_by('name')
    serializer_class=HealthCategorySerializer

class HealthCategoryDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset=HealthCategory.objects.all()
    serializer_class=HealthCategorySerializer


class HealthArticleListCreateView(generics.ListCreateAPIView):
    queryset = HealthArticle.objects.select_related('category').all()
    serializer_class = HealthArticleSerializer

class HealthArticleDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset=HealthArticle.objects.select_related('category').all()
    serializer_class=HealthArticleSerializer