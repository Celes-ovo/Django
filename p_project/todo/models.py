from django.db import models

# Create your models here.
class Todo(models.Model):
    id = models.IntegerField(primary_key=True)
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    created = models.DateTimeField(auto_now_add=True)
    complete = models.BooleanField(default=False)
    importance = models.BooleanField(default=False)

    def __str__(self):
        return self.title