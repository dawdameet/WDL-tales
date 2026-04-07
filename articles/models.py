from django.db import models

class Post(models.Model):
    postTitle = models.CharField(max_length=50)
    postContent = models.CharField(max_length=200)
    postCreatedAt = models.DateTimeField(auto_now_add=True) 
    upVotes = models.IntegerField(default=0)
    def __str__(self):
        return self.postTitle