from django.urls import path
from .views import (
    HealthCategoryListCreateView,
    HealthCategoryDetailView,
    HealthArticleListCreateView,
    HealthArticleDetailView,
)

urlpatterns = [
    path("categories/", HealthCategoryListCreateView.as_view(), name="category-list"),
    path("categories/<int:pk>/", HealthCategoryDetailView.as_view(), name="category-detail"),
    path("articles/", HealthArticleListCreateView.as_view(), name="article-list"),
    path("articles/<int:pk>/", HealthArticleDetailView.as_view(), name="article-detail"),

    
]