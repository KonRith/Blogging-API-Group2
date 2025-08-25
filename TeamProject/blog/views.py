#! Here
from rest_framework import viewsets, permissions
from rest_framework.permissions import IsAuthenticatedOrReadOnly, IsAdminUser
from .models import BlogPost, Comment, Tag
from .serializers import BlogPostSerializer, CommentSerializer, TagSerializer, User

class IsAuthorOrReadOnly(permissions.BasePermission):
    """
    Custom permission: only authors or admins can edit/delete.
    """

    def has_object_permission(self, request, view, obj):
        # Read permissions are allowed to any request
        if request.method in permissions.SAFE_METHODS:
            return True
        # Write permissions: admin or author only
        return request.user == obj.author or request.user.is_staff


#! Here 4.4
from rest_framework.pagination import PageNumberPagination
class SmallPagePagination(PageNumberPagination):
    page_size = 5 #custom pagination
    page_query_param='page_size'
    max_page_size =5

class BlogPostViewSet(viewsets.ModelViewSet):
    queryset = BlogPost.objects.all()
    serializer_class = BlogPostSerializer
    permission_classes = [IsAuthenticatedOrReadOnly, IsAuthorOrReadOnly]
    lookup_field = 'pk'
    pagination_class = SmallPagePagination   #! override pagination on blogpostviewset to page-size = 5


class CommentViewSet(viewsets.ModelViewSet):
    queryset = Comment.objects.select_related('post').all()
    serializer_class = CommentSerializer
    permission_classes = [IsAuthenticatedOrReadOnly, IsAuthorOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)


#! 4.3
class TagViewSet(viewsets.ModelViewSet):
    queryset = Tag.objects.all()
    serializer_class = TagSerializer

    def get_permissions(self):
        # Anyone can list/retrieve; only admins can create/update/delete
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [permissions.IsAdminUser()]
        return [permissions.AllowAny()]



#! Here 4.1.2
from rest_framework import generics
from .serializers import UserSerializer

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.AllowAny]
    

