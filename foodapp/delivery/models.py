from django.db import models
from orders.models import Order
from django.core.exceptions import ValidationError

# Create your models here.

class Delivery(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('preparing', 'Preparing'),
        ('on_the_way', 'On the way'),
        ('delivered', 'Delivered'),
        ('cancelled', 'Cancelled'),
    ]
    
    order = models.OneToOneField(Order, on_delete=models.CASCADE, related_name='delivery')
    address = models.TextField()
    phone_number = models.CharField(max_length=15)
    delivery_fee = models.DecimalField(max_digits=6, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    delivery_notes = models.TextField(blank=True)
    estimated_time = models.TimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Delivery for Order #{self.order.id}"
    
    def clean(self):
        if self.order.order_type != 'delivery':
            raise ValidationError('Delivery can only be created for delivery orders.')
    
    def save(self, *args, **kwargs):
        self.clean()
        super().save(*args, **kwargs)

class DeliveryArea(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    delivery_fee = models.DecimalField(max_digits=6, decimal_places=2)
    estimated_time_minutes = models.IntegerField(help_text="Estimated delivery time in minutes")
    is_available = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return f"{self.name} - KES {self.delivery_fee}"
