
from rest_framework import serializers


class ChatRequestSerializer(serializers.Serializer):
    question = serializers.CharField(
        min_length=3,
        max_length=500,
        trim_whitespace=True
    )
