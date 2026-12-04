from rest_framework import generics,filters
from .permissions import IsAdminOrReadOnly
from .models import HealthArticle,HealthCategory
from .serializers import HealthArticleSerializer,HealthCategorySerializer


class HealthCategoryListCreateView(generics.ListCreateAPIView):
    queryset=HealthCategory.objects.all().order_by('name')
    serializer_class=HealthCategorySerializer
    permission_classes = [IsAdminOrReadOnly]

class HealthCategoryDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset=HealthCategory.objects.all()
    serializer_class=HealthCategorySerializer
    permission_classes = [IsAdminOrReadOnly]


class HealthArticleListCreateView(generics.ListCreateAPIView):
    queryset = HealthArticle.objects.select_related('category').all()
    serializer_class = HealthArticleSerializer

    filter_backends = [filters.SearchFilter]
    search_fields = ['title', 'content']
    
    permission_classes = [IsAdminOrReadOnly]

class HealthArticleDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset=HealthArticle.objects.select_related('category').all()
    serializer_class=HealthArticleSerializer
    permission_classes = [IsAdminOrReadOnly]