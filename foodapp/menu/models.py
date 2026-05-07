from django.db import models
from django.urls import reverse

# Create your models here.

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    
    class Meta:
        verbose_name_plural = "Categories"
        ordering = ['name']
    
    def __str__(self):
        return self.name

class Food(models.Model):
    CATEGORY_CHOICES = [
        ('meals', 'Meals'),
        ('drinks', 'Drinks'),
        ('desserts', 'Desserts'),
    ]
    
    name = models.CharField(max_length=200)
    category = models.CharField(max_length=100, choices=CATEGORY_CHOICES)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    description = models.TextField()
    image = models.ImageField(upload_to='foods/', blank=True, null=True)
    available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['category', 'name']
    
    def __str__(self):
        return self.name
    
    def get_absolute_url(self):
        return reverse('menu:food_detail', kwargs={'pk': self.pk})
    
    def get_primary_image(self):
        """Get the primary image or first available image"""
        images = self.images.all()
        if images.exists():
            primary_image = images.filter(is_primary=True).first()
            return primary_image.image if primary_image else images.first().image
        return None
    
    def get_all_images(self):
        """Get all images for this food item"""
        return self.images.all()

class FoodImage(models.Model):
    food = models.ForeignKey(Food, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='foods/')
    caption = models.CharField(max_length=200, blank=True)
    is_primary = models.BooleanField(default=False, help_text="Mark this as the primary image")
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-is_primary', 'created_at']
    
    def __str__(self):
        return f"{self.food.name} - Image {self.id}"
    
    def save(self, *args, **kwargs):
        # Ensure only one primary image per food
        if self.is_primary:
            FoodImage.objects.filter(food=self.food, is_primary=True).update(is_primary=False)
        super().save(*args, **kwargs)
