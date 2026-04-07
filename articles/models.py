from django.db import models

class Post(models.Model):
    postTitle = models.CharField(max_length=50)
    postContent = models.CharField(max_length=200)
    postCreatedAt = models.DateTimeField(auto_now_add=True) 
    upVotes = models.IntegerField(default=0)
    def __str__(self):
        return self.postTitle

# articles/models.py
from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    bio = models.TextField(max_length=500, blank=True)
    profile_photo = models.ImageField(upload_to='profile_photos/', blank=True, null=True)
    location = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return f"{self.user.email}'s Profile"