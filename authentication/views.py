from rest_framework import status, generics
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from .serializers import RegisterSerializer

class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        
        if serializer.is_valid():
            # Tangkap objek user yang baru saja dibuat oleh serializer
            user = serializer.save() 
            
            return Response({
                "status": "success",
                "message": "Akun Call-Hub berhasil dibuat!",
                "data": {
                    "username": user.username,  # Mengambil langsung dari objek database
                    "email": user.email,        # Jauh lebih aman dari KeyError
                    "role": user.role
                }
            }, status=status.HTTP_201_CREATED)
            
        return Response({
            "status": "error",
            "errors": serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)