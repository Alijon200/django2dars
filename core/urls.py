from django.urls import path, include
from . import views
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register("", views.NoteModelViewSet, basename='notes')


urlpatterns = [
    # take Token and registrate 
     path("auth/register/", views.SignupApiViewWithSchema.as_view(), name='register'),
    path("auth/login/", views.TokenObtainPairViewWithSchema.as_view(), name="login"),
    path("auth/refresh/", views.TokenRefreshViewWithSchema.as_view(), name="refresh"),

    #Note view
    path("notes/", include(router.urls)),
]
