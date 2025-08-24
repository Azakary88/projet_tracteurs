# users/views.py

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .serializers import UserSerializer
from rest_framework import generics, permissions, status
from .models import User
from rest_framework.response import Response

class MeView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        serializer = UserSerializer(request.user)
        return Response(serializer.data)

class CreateUserByRoleView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]

    def create(self, request, *args, **kwargs):
        current_user = request.user
        data = request.data.copy()

        # Logique de création selon le rôle de celui qui fait la requête
        if current_user.role == 'admin':
            if data.get('role') != 'agent':
                return Response({'error': 'Un admin peut seulement créer des agents.'}, status=status.HTTP_403_FORBIDDEN)
        elif current_user.role == 'agent':
            if data.get('role') != 'farmer':
                return Response({'error': 'Un agent peut seulement créer des agriculteurs.'}, status=status.HTTP_403_FORBIDDEN)
        else:
            return Response({'error': 'Vous ne pouvez pas créer d\'utilisateur.'}, status=status.HTTP_403_FORBIDDEN)

        return super().create(request, *args, **kwargs)