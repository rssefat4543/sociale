from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth import get_user_model
from .models import Post, PostMedia


User = get_user_model()  


class PostMediaInline(admin.TabularInline):
    model = PostMedia
    extra = 1
    readonly_fields = ['id', 'file']


class PostInline(admin.TabularInline):
    model = Post
    extra = 0
    readonly_fields = ['id', 'title', 'type', 'price', 'created_at']
    show_change_link = True


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'type', 'price', 'user', 'created_at'] 
    search_fields = ['title', 'description', 'user__username']
    list_filter = ['type', 'created_at']
    inlines = [PostMediaInline]
    ordering = ['-created_at']

@admin.register(PostMedia)
class PostMediaAdmin(admin.ModelAdmin):
    list_display = ['id', 'post', 'file']
    search_fields = ['post__title']
    list_filter = ['post']

class CustomUserAdmin(BaseUserAdmin):
    inlines = [PostInline]  # show posts under each user
    list_display = ['username', 'email', 'first_name', 'last_name', 'is_staff', 'is_active']
    list_filter = ['is_staff', 'is_superuser', 'is_active', 'date_joined']
    search_fields = ['username', 'email', 'first_name', 'last_name']
    ordering = ['username']

admin.site.register(User, CustomUserAdmin)