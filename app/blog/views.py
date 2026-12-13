from django.core.cache import cache

from rest_framework.generics import (
    ListCreateAPIView,
    RetrieveUpdateDestroyAPIView,
)
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from rest_framework.response import Response

from .models import Post
from .serializers import PostSerializer
from .permissions import IsAuthorOrReadOnly
from .constants import (
    POST_LIST_CACHE_KEY,
    POST_LIST_CACHE_TIMEOUT,
)


class PostListCreateView(ListCreateAPIView):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def list(self, request, *args, **kwargs):
        cached_posts = cache.get(POST_LIST_CACHE_KEY)

        if cached_posts is not None:
            return Response(
                cached_posts,
                headers={"X-Cache": "HIT"},
            )

        response = super().list(request, *args, **kwargs)

        cache.set(
            POST_LIST_CACHE_KEY,
            response.data,
            timeout=POST_LIST_CACHE_TIMEOUT,
        )

        response["X-Cache"] = "MISS"

        return response

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)


class PostDetailView(RetrieveUpdateDestroyAPIView):
    queryset = Post.objects.all()
    serializer_class = PostSerializer

    permission_classes = [
        IsAuthenticatedOrReadOnly,
        IsAuthorOrReadOnly,
    ]