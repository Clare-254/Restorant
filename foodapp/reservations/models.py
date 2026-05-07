from django.db import models
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError

# Create your models here.

class Reservation(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('cancelled', 'Cancelled'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    date = models.DateField()
    time = models.TimeField()
    guests = models.IntegerField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    special_requests = models.TextField(blank=True)
    phone_number = models.CharField(max_length=15)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['date', 'time']
    
    def __str__(self):
        return f"Reservation for {self.user.username} on {self.date} at {self.time}"
    
    def clean(self):
        # Convert guests to int if it's a string
        try:
            guests_count = int(self.guests)
        except (ValueError, TypeError):
            raise ValidationError('Number of guests must be a valid number.')
        
        if guests_count <= 0:
            raise ValidationError('Number of guests must be positive.')
        if guests_count > 20:
            raise ValidationError('Maximum 20 guests allowed.')
        
        # Update the guests field with the integer value
        self.guests = guests_count
    
    def save(self, *args, **kwargs):
        self.clean()
        super().save(*args, **kwargs)

class Table(models.Model):
    table_number = models.CharField(max_length=10, unique=True)
    capacity = models.IntegerField()
    location = models.CharField(max_length=50, help_text="e.g., Indoor, Outdoor, Patio")
    
    class Meta:
        ordering = ['table_number']
    
    def __str__(self):
        return f"Table {self.table_number} ({self.capacity} seats)"
