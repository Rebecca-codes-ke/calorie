from django.db import models
from django.utils import timezone

# Create your models here.
class FoodItem(models.Model):
    name = models.CharField(max_length=200)
    calories = models.IntegerField()
    date_added = models.DateTimeField(default=timezone.now)
    
    def __str__(self):
        return self.name
    
    class Meta:
        ordering = ['-date_added']