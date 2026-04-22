from django.contrib.auth.models import User
from django.db import models

class Court(models.Model):
    name = models.CharField(max_length=200)
    location = models.TextField(max_length=500)
    description = models.TextField(max_length=2000)

    class Meta:
        verbose_name = "Pickleball Court"
        verbose_name_plural = "Pickleball Courts"

    def __str__(self) -> str:
        return self.name
    
class Schedule(models.Model):
    title = models.CharField(max_length=200)
    court = models.ForeignKey(Court, on_delete=models.CASCADE, related_name="schedule")
    start_time = models.TimeField()
    end_time = models.TimeField()
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="schedule")
    notes = models.TextField(max_length=2000)

    class Meta:
        verbose_name = "Court Schedule"
        verbose_name_plural = "Court Schedules"

    def __str__(self) -> str:
        return self.title
