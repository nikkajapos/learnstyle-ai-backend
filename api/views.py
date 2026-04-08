from django.contrib.auth.models import User
from rest_framework import generics, permissions, viewsets
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import LearningModule, Assessment
from .serializers import (
    RegisterSerializer,
    UserSerializer,
    LearningModuleSerializer,
    AssessmentSerializer,
)


class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]


class ProfileView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        serializer = UserSerializer(request.user)
        return Response({
            "status": "success",
            "user": serializer.data
        })


class LearningModuleViewSet(viewsets.ModelViewSet):
    serializer_class = LearningModuleSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return LearningModule.objects.filter(user=self.request.user).order_by('-created_at')

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class AssessmentViewSet(viewsets.ModelViewSet):
    serializer_class = AssessmentSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Assessment.objects.filter(user=self.request.user).order_by('-taken_at')

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)