from django.db import models
from src.apps.cats.models import Cat


class Mission(models.Model):
    cat = models.ForeignKey(Cat, on_delete=models.CASCADE, null=True, blank=True, related_name='missions')
    completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.cat.name} - {self.completed}"


class Target(models.Model):
    mission = models.ForeignKey(Mission, on_delete=models.CASCADE, related_name='targets')
    name = models.CharField(max_length=255)
    country = models.CharField(max_length=100)
    notes = models.TextField(blank=True)
    completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} - {'Completed' if self.completed else 'In Progress'}"