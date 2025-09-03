from django.shortcuts import render # type: ignore
from .serializers import *
from .models import theUser
from rest_framework import generics # type: ignore
from rest_framework.permissions import IsAuthenticated , AllowAny # type: ignore
from .permissions import IsProf

class UserRegisterCreate(generics.CreateAPIView):
  queryset = theUser.objects.all()
  serializer_class = UserRegisterSerializer
  permission_classes = [AllowAny]

class UserListView(generics.ListAPIView):
  queryset = theUser.objects.all()
  serializer_class = UserViewSerializer
  permission_classes = [IsAuthenticated, IsProf]

class UserDetailView(generics.RetrieveAPIView):
  queryset = theUser.objects.all()
  serializer_class = UserViewSerializer
  permission_classes = [IsAuthenticated, IsProf]

class UserUpdateView(generics.UpdateAPIView):
  queryset = theUser.objects.all()
  serializer_class = UserViewSerializer
  permission_classes = [IsAuthenticated, IsProf]

class UserDeleteView(generics.DestroyAPIView):
  queryset = theUser.objects.all()
  serializer_class = UserViewSerializer 
  permission_classes = [IsAuthenticated, IsProf]