from django.db import models


class HealthCategory(models.Model):
    name=models.CharField(max_length=100,unique=True)
    description=models.TextField(blank=True)

    def __str__(self):
        return self.name

class HealthArticle(models.Model):
    category=models.ForeignKey(
        HealthCategory,
        on_delete=models.PROTECT,
        related_name='articles'
    )
    title=models.CharField(max_length=200)
    content=models.TextField()
    source_url=models.URLField(blank=True)

    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
