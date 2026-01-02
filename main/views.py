from django.shortcuts import render
from rest_framework import generics, permissions, viewsets
from .models import User, Task
from .serializers import RegisterSerializer, ProfileSerializer, TaskSerializer

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    
class ProfileView(generics.RetrieveAPIView):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = ProfileSerializer
    
    def get_object(self):
        return self.request.user
    
class TaskViewSet(viewsets.ModelViewSet):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    
    def get_permissions(self):
        if self.action == 'create':
            return [permissions.IsAuthenticated()]
        if self.action in ['update', 'partial_update', 'destroy']:
            return [permissions.IsAuthenticated()]
        return [permissions.AllowAny()]
    
    def perfom_create(self, serializer):
        serializer.save(owner=self.request.user)
        
    def pefom_update(self, serializer):
        task = self.get.object()
        if task.owner != self.request.user:
            from rest_framework.exceptions import PermissionDenied
            raise PermissionDenied('Вы не автор задачи')
        serializer.save()
        
    def perform_destroy(self, instance):
        if instance.owner != self.request.user:
            from rest_framework.exceptions import PermissionDenied
            raise PermissionDenied('Вы не автор задачи')
        instance.delete()