from rest_framework.routers import DefaultRouter
from .views import PostViewSet, RegisterView, CommentViewSet
from django.urls import path, re_path
from rest_framework_simplejwt.views import TokenObtainPairView,TokenRefreshView
from .views import LogoutView
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

schema_view = get_schema_view(
    openapi.Info(
        title="Blog API",
        default_version="v1",
        description="API documentation for my Blog project"
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)


router = DefaultRouter()
router.register('posts', PostViewSet),
router.register('comments', CommentViewSet)


urlpatterns = router.urls + [
    path('register/', RegisterView.as_view(), name='register'),
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_view'),
    path('refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('swagger/', schema_view.with_ui('swagger',cache_timeout=0)),
    path('redoc/', schema_view.with_ui('redoc',cache_timeout=0)),
]
