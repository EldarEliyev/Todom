from django.db import models

class Task(models.Model):
    title = models.CharField(max_length=100)
    content = models.TextField(blank=True)
    is_premium = models.BooleanField(default=False)
    is_vip = models.BooleanField(default=False)
    is_completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    