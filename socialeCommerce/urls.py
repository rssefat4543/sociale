from django.urls import path
from .views import (
    UserListCreateAPIView,
    PostListCreateAPIView,
    PostDetailAPIView,
    UserDetailAPIView,
    CommentListCreateAPIView,
    ConversationListCreateAPIView,
    MessageListCreateAPIView,
    RegisterAPIView,
    LoginAPIView,
    index,
)



app_name = 'socialeCommerse'

urlpatterns = [
    path('index/', index, name='index'),
    path('users/', UserListCreateAPIView.as_view()),
    path('users/<int:pk>/', UserDetailAPIView.as_view()),
    path('posts/', PostListCreateAPIView.as_view()),
    path('posts/<int:pk>/', PostDetailAPIView.as_view()),

    path('comments/',     CommentListCreateAPIView.as_view()),

    path('conversations/', ConversationListCreateAPIView.as_view()),
    path('messages/', MessageListCreateAPIView.as_view()),
    path('auth/register/', RegisterAPIView.as_view(), name='register'),
    path('auth/login/', LoginAPIView.as_view(), name='login'),
]
