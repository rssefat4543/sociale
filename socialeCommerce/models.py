from django.db import models
from django.contrib.auth.models import AbstractUser



# USER MODEL
class User(AbstractUser):
    profile_image = models.ImageField(upload_to='profiles/', blank=True, null=True)
    bio = models.TextField(blank=True)

    def __str__(self):
        return self.username


# POST MODEL (SOCIAL + PRODUCT)
class Post(models.Model):
    POST_TYPE = (
        ('product', 'Product'),
        ('general', 'General'),
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='posts')
    type = models.CharField(max_length=10, choices=POST_TYPE)
    title = models.CharField(max_length=255, blank=True)
    description = models.TextField()

    # product related fields
    price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    is_available = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.type}"



# MEDIA (IMAGE / VIDEO)
class PostMedia(models.Model):

    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='media')
    file = models.FileField(upload_to='post_media/')

def __str__(self):
    return f"Media for Post {self.post.id}"

# COMMENT SYSTEM
class Comment(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments')

    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)



# CHAT SYSTEM
class Conversation(models.Model):
    participants = models.ManyToManyField(User, related_name='conversations')
    post = models.ForeignKey(Post, on_delete=models.CASCADE, null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Conversation {self.id}"


class Message(models.Model):
    conversation = models.ForeignKey(Conversation, on_delete=models.CASCADE, related_name='messages')

    sender = models.ForeignKey(User, on_delete=models.CASCADE)
    text = models.TextField(blank=True)

    media = models.FileField(upload_to='chat_media/', blank=True, null=True)

    is_seen = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Message from {self.sender.username}"