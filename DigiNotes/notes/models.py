from django.db import models
from django.contrib.auth.models import User  # Import the User model

class Note(models.Model):
    # Set default user with id=1, adjust it based on an existing user in your DB
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True)  # Use default user (user with id=1)
    title = models.CharField(max_length=100)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
