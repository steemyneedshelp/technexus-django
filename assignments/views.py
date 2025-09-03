# assignments/views.py
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from users.permissions import IsProfOrReadOnly
from .models import assignments
from .serializers import AssignmentSerializer

class AssignmentListCreateView(generics.ListCreateAPIView):
    queryset = assignments.objects.all().order_by("-id")
    serializer_class = AssignmentSerializer
    permission_classes = [IsAuthenticated, IsProfOrReadOnly]

    def perform_create(self, serializer):  # NEW
        serializer.save(created_by=self.request.user)

class AssignmentDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = assignments.objects.all()
    serializer_class = AssignmentSerializer
    permission_classes = [IsAuthenticated, IsProfOrReadOnly]
