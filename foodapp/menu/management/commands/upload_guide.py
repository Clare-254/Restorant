from django.core.management.base import BaseCommand
from django.urls import reverse
from django.conf import settings
from menu.models import Food, FoodImage

class Command(BaseCommand):
    help = 'Show guide for uploading real food images'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('📸 Food Image Upload Guide'))
        self.stdout.write('=' * 50)
        
        self.stdout.write('\n🔧 Method 1: Django Admin Interface (Recommended)')
        self.stdout.write('-' * 45)
        self.stdout.write('1. Start the server: python manage.py runserver')
        self.stdout.write('2. Go to: http://127.0.0.1:8000/admin/')
        self.stdout.write('3. Login with your admin credentials')
        self.stdout.write('4. Click on "Food images"')
        self.stdout.write('5. Click "Add food image"')
        self.stdout.write('6. Select the food item from the dropdown')
        self.stdout.write('7. Upload your image file')
        self.stdout.write('8. Add a caption (optional)')
        self.stdout.write('9. Check "Is primary" if this is the main image')
        self.stdout.write('10. Click "Save"')
        
        self.stdout.write('\n📁 Method 2: Direct File Upload')
        self.stdout.write('-' * 30)
        self.stdout.write('1. Place your images in: media/foods/')
        self.stdout.write('2. Use the admin interface to link them to food items')
        
        self.stdout.write('\n🍔 Current Food Items:')
        self.stdout.write('-' * 20)
        
        foods = Food.objects.all()
        if foods.exists():
            for food in foods:
                image_count = food.images.count()
                status = f"({image_count} images)" if image_count > 0 else "(no images)"
                self.stdout.write(f'• {food.name} - {food.get_category_display} {status}')
        else:
            self.stdout.write('No food items found. Run create_sample_data first.')
        
        self.stdout.write('\n📋 Image Requirements:')
        self.stdout.write('-' * 20)
        self.stdout.write('• Format: JPG, PNG, GIF, WebP')
        self.stdout.write('• Size: Recommended 800x600 pixels or larger')
        self.stdout.write('• File size: Under 5MB per image')
        self.stdout.write('• Quality: High resolution for better display')
        
        self.stdout.write('\n🎯 Tips for Great Food Photos:')
        self.stdout.write('-' * 35)
        self.stdout.write('• Use natural lighting')
        self.stdout.write('• Show the food from multiple angles')
        self.stdout.write('• Include close-ups for details')
        self.stdout.write('• Use 3-4 images per food item')
        self.stdout.write('• Mark the best image as "primary"')
        
        self.stdout.write('\n🌐 Server Status:')
        self.stdout.write('-' * 15)
        self.stdout.write(f'Media URL: {settings.MEDIA_URL}')
        self.stdout.write(f'Media Root: {settings.MEDIA_ROOT}')
        
        self.stdout.write('\n✅ Ready to upload!')
        self.stdout.write('Start your server and visit the admin panel to begin uploading real food images.')
