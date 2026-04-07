from django.db import models
from django.contrib.auth.models import User
class Post(models.Model):
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='posts', null=True)
    postTitle = models.CharField(max_length=50)
    postContent = models.TextField() # Changed to TextField for longer content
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