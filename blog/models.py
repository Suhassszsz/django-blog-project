# blog/models.py

from django.db import models

class Post(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    author = models.CharField(max_length=100) # For now, we'll use a simple CharField for the author
    pub_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title