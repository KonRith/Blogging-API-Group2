#! Here
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from blog.views import BlogPostViewSet, CommentViewSet, TagViewSet
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

router = DefaultRouter()
router.register(r'posts', BlogPostViewSet, basename='post')
router.register(r'comments', CommentViewSet, basename='comment')
router.register(r'tags', TagViewSet, basename='tag')

urlpatterns = [
    path('api/', include(router.urls)),
    # JWT endpoints
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]

#! Here 4.1.3
from blog.views import RegisterView

urlpatterns += [
    path('api/register/', RegisterView.as_view(), name='register'),
]


