
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny
from rest_framework.response import Response

from .serializers import ChatRequestSerializer
from .services import find_relevant_articles


class ChatView(APIView):

    permission_classes = [AllowAny]

    def post(self, request):

        serializer = ChatRequestSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        question = serializer.validated_data["question"]

        results = find_relevant_articles(question)

        if results:
            message = (
                "I found some healthcare articles "
                "that may be relevant to your question."
            )
        else:
            message = (
                "I couldn't find matching information "
                "in the current knowledge base. "
                "Try different keywords or consult "
                "a qualified healthcare professional."
            )

        return Response({
            "question": question,
            "message": message,
            "results": results,
            "disclaimer": (
                "MediAssist provides general educational "
                "information. It does not diagnose medical "
                "conditions or replace professional medical advice."
            ),
            "emergency_notice": (
                "For a possible medical emergency, contact "
                "local emergency services immediately."
            )
        })
