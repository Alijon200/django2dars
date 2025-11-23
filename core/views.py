from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from .serializer import SignupSerializer, NoteSerializer, LoginSerializer
from rest_framework import status
from rest_framework.viewsets import ModelViewSet
from .models import Note
from rest_framework.permissions import IsAuthenticated
from drf_spectacular.utils import extend_schema, OpenApiExample
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView





class SignupApiView(APIView):
    serializer_class = SignupSerializer
    def post(self, request):
        serializer = self.serializer_class(data = request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(
            {"success": "User successfully registered"},
            status=status.HTTP_201_CREATED
        )
    

@extend_schema(tags=["Notes"])
class NoteModelViewSet(ModelViewSet):
    serializer_class = NoteSerializer
    queryset = Note.objects.all()
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(owner = self.request.user)

    
    def get_queryset(self):
        return Note.objects.filter(owner=self.request.user)
    
    @extend_schema(
            summary="Foydalanuvchining notelarini olish",
            description="Faqat login qilgan foydalanuvchining notelari qaytariladi"
    )
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)

    
    @extend_schema(
            summary="Foydalanuvchining notelarini yaratish",
            description="Faqat login qilgan foydalanuvchining note yarata oladi",
            request=NoteSerializer,
    examples=[
        OpenApiExample(
            "Note Request",
            value={
                "text": "salom", 
                "content": "birnima"},
            request_only=True
        ),
        OpenApiExample(
            "Note Response",
            value={
                "text": "salom",
                "content": "birnima",
                "created_at":"23-11-2025",
                "owner":"kimdur"
            },
            response_only=True
        )
    ]   
    )
    def create(self, request, *args, **kwargs):
        return super().create(request, *args, **kwargs)
    
    
    @extend_schema(
        summary="ID boyicha note olish",
        description="Faqat login qilgan foydalanuvchining ID boyicha note qaytariladi"
    )
    def retrieve(self, request, *args, **kwargs):
        return super().retrieve(request, *args, **kwargs)
    
    
    @extend_schema(
        summary="Note yangilash",
        description="Foydalanuvchi faqat o'z note'ini yangilay oladi"
    )
    def update(self, request, *args, **kwargs):
        return super().update(request, *args, **kwargs)
    

    @extend_schema(
        summary="Note yangilash (PATCH)",
        description="Foydalanuvchi faqat o'z note'ini qisman yangilay oladi"
    )
    def partial_update(self, request, *args, **kwargs):
        return super().partial_update(request, *args, **kwargs)
    

    
    @extend_schema(
        summary="Note o'chirish",
        description="Foydalanuvchi faqat o'z note'ini o'chira oladi"
    )
    def destroy(self, request, *args, **kwargs):
        return super().destroy(request, *args, **kwargs)
    


    

@extend_schema(
    tags=["Auth"],
    summary="Royxatdan otish",
    description="Siz oz notlaringizni yaratish uchun royhatdan oting"
    )
class SignupApiViewWithSchema(SignupApiView):
    pass


@extend_schema(
    tags=["Auth"],
    summary="Login qilish",
    description="Siz royhatdan otgandan keyin login qila olasiz",
    request=LoginSerializer,
    examples=[
        OpenApiExample(
            "Login Request",
            value={
                "username": "alijon", 
                "password": "alijon"},
            request_only=True
        ),
        OpenApiExample(
            "Login Response",
            value={
                "refresh": "eyJ0eXAiOiJKV1QiLCJh...",
                "access": "eyJ0eXAiOiJKV1QiLCJh..."
            },
            response_only=True
        )
    ]
)
class TokenObtainPairViewWithSchema(TokenObtainPairView):
    pass


@extend_schema(
    tags=["Auth"],
    summary="Refresh token",
    description="Agar sizning access tokeningiz exparid bolgan bolsa refresh token yordamida yangilang!"
    )
class TokenRefreshViewWithSchema(TokenRefreshView):
    pass


