from django.core.management.base import BaseCommand
from django.core.files.base import ContentFile
from menu.models import Food, FoodImage
import random

class Command(BaseCommand):
    help = 'Add sample images to existing food items'

    def handle(self, *args, **options):
        foods = Food.objects.all()
        
        # Sample image data (base64 encoded 1x1 pixel images for demonstration)
        # In a real application, you would use actual image files
        sample_images = [
            {
                'name': 'chicken_burger_1.jpg',
                'caption': 'Delicious chicken burger with fresh vegetables',
                'color': '#FF6B6B'
            },
            {
                'name': 'chicken_burger_2.jpg', 
                'caption': 'Chicken burger side view with fries',
                'color': '#4ECDC4'
            },
            {
                'name': 'chicken_burger_3.jpg',
                'caption': 'Close-up of chicken burger patty',
                'color': '#45B7D1'
            },
            {
                'name': 'chicken_burger_4.jpg',
                'caption': 'Chicken burger with special sauce',
                'color': '#96CEB4'
            },
            {
                'name': 'beef_steak_1.jpg',
                'caption': 'Perfectly grilled beef steak',
                'color': '#FFEAA7'
            },
            {
                'name': 'beef_steak_2.jpg',
                'caption': 'Beef steak with vegetables',
                'color': '#DDA0DD'
            },
            {
                'name': 'beef_steak_3.jpg',
                'caption': 'Medium rare beef steak',
                'color': '#98D8C8'
            },
            {
                'name': 'beef_steak_4.jpg',
                'caption': 'Beef steak close-up',
                'color': '#F7DC6F'
            },
            {
                'name': 'grilled_chicken_1.jpg',
                'caption': 'Grilled chicken breast',
                'color': '#BB8FCE'
            },
            {
                'name': 'grilled_chicken_2.jpg',
                'caption': 'Grilled chicken with herbs',
                'color': '#85C1E2'
            },
            {
                'name': 'grilled_chicken_3.jpg',
                'caption': 'Grilled chicken platter',
                'color': '#F8C471'
            },
            {
                'name': 'grilled_chicken_4.jpg',
                'caption': 'Grilled chicken with rice',
                'color': '#82E0AA'
            },
            {
                'name': 'pizza_1.jpg',
                'caption': 'Vegetarian pizza full view',
                'color': '#F1948A'
            },
            {
                'name': 'pizza_2.jpg',
                'caption': 'Pizza slice close-up',
                'color': '#85929E'
            },
            {
                'name': 'pizza_3.jpg',
                'caption': 'Pizza with fresh toppings',
                'color': '#A569BD'
            },
            {
                'name': 'pizza_4.jpg',
                'caption': 'Hot pizza from oven',
                'color': '#5DADE2'
            },
            {
                'name': 'fish_chips_1.jpg',
                'caption': 'Fish and chips plate',
                'color': '#48C9B0'
            },
            {
                'name': 'fish_chips_2.jpg',
                'caption': 'Crispy fried fish',
                'color': '#F5B7B1'
            },
            {
                'name': 'fish_chips_3.jpg',
                'caption': 'Fish and chips with lemon',
                'color': '#A9DFBF'
            },
            {
                'name': 'fish_chips_4.jpg',
                'caption': 'Golden fish fillet',
                'color': '#F9E79F'
            },
            {
                'name': 'pasta_1.jpg',
                'caption': 'Pasta carbonara close-up',
                'color': '#D7BDE2'
            },
            {
                'name': 'pasta_2.jpg',
                'caption': 'Pasta with bacon',
                'color': '#AED6F1'
            },
            {
                'name': 'pasta_3.jpg',
                'caption': 'Creamy pasta dish',
                'color': '#A3E4D7'
            },
            {
                'name': 'pasta_4.jpg',
                'caption': 'Pasta with parmesan',
                'color': '#FAD7A0'
            },
            {
                'name': 'orange_juice_1.jpg',
                'caption': 'Fresh orange juice glass',
                'color': '#F39C12'
            },
            {
                'name': 'orange_juice_2.jpg',
                'caption': 'Orange juice with orange slice',
                'color': '#E67E22'
            },
            {
                'name': 'orange_juice_3.jpg',
                'caption': 'Fresh squeezed orange juice',
                'color': '#D68910'
            },
            {
                'name': 'orange_juice_4.jpg',
                'caption': 'Orange juice in glass',
                'color': '#CA6F1E'
            },
            {
                'name': 'mango_smoothie_1.jpg',
                'caption': 'Mango smoothie glass',
                'color': '#FFD700'
            },
            {
                'name': 'mango_smoothie_2.jpg',
                'caption': 'Mango smoothie with mango',
                'color': '#FFA500'
            },
            {
                'name': 'mango_smoothie_3.jpg',
                'caption': 'Creamy mango smoothie',
                'color': '#FF8C00'
            },
            {
                'name': 'mango_smoothie_4.jpg',
                'caption': 'Mango smoothie close-up',
                'color': '#FF6347'
            },
            {
                'name': 'iced_coffee_1.jpg',
                'caption': 'Iced coffee glass',
                'color': '#6F4E37'
            },
            {
                'name': 'iced_coffee_2.jpg',
                'caption': 'Iced coffee with ice',
                'color': '#8B4513'
            },
            {
                'name': 'iced_coffee_3.jpg',
                'caption': 'Cold brewed coffee',
                'color': '#A0522D'
            },
            {
                'name': 'iced_coffee_4.jpg',
                'caption': 'Iced coffee with cream',
                'color': '#D2691E'
            },
            {
                'name': 'soda_1.jpg',
                'caption': 'Soda can collection',
                'color': '#DC143C'
            },
            {
                'name': 'soda_2.jpg',
                'caption': 'Refreshing soda drinks',
                'color': '#FF1493'
            },
            {
                'name': 'soda_3.jpg',
                'caption': 'Soda with ice',
                'color': '#FF69B4'
            },
            {
                'name': 'soda_4.jpg',
                'caption': 'Cold soda bottles',
                'color': '#FFB6C1'
            },
            {
                'name': 'lemonade_1.jpg',
                'caption': 'Fresh lemonade glass',
                'color': '#FFF700'
            },
            {
                'name': 'lemonade_2.jpg',
                'caption': 'Lemonade with lemon',
                'color': '#FFD700'
            },
            {
                'name': 'lemonade_3.jpg',
                'caption': 'Sweet lemonade',
                'color': '#FFA500'
            },
            {
                'name': 'lemonade_4.jpg',
                'caption': 'Lemonade with mint',
                'color': '#FF8C00'
            },
            {
                'name': 'chocolate_cake_1.jpg',
                'caption': 'Chocolate cake slice',
                'color': '#654321'
            },
            {
                'name': 'chocolate_cake_2.jpg',
                'caption': 'Rich chocolate cake',
                'color': '#8B4513'
            },
            {
                'name': 'chocolate_cake_3.jpg',
                'caption': 'Chocolate cake close-up',
                'color': '#A0522D'
            },
            {
                'name': 'chocolate_cake_4.jpg',
                'caption': 'Chocolate cake with frosting',
                'color': '#D2691E'
            },
            {
                'name': 'ice_cream_1.jpg',
                'caption': 'Ice cream sundae',
                'color': '#FFB6C1'
            },
            {
                'name': 'ice_cream_2.jpg',
                'caption': 'Vanilla ice cream',
                'color': '#FFC0CB'
            },
            {
                'name': 'ice_cream_3.jpg',
                'caption': 'Ice cream with toppings',
                'color': '#FFDAB9'
            },
            {
                'name': 'ice_cream_4.jpg',
                'caption': 'Ice cream sundae close-up',
                'color': '#FFE4E1'
            },
            {
                'name': 'fruit_salad_1.jpg',
                'caption': 'Fresh fruit salad',
                'color': '#FF6347'
            },
            {
                'name': 'fruit_salad_2.jpg',
                'caption': 'Mixed fruit bowl',
                'color': '#FF7F50'
            },
            {
                'name': 'fruit_salad_3.jpg',
                'caption': 'Colorful fruit salad',
                'color': '#FFA07A'
            },
            {
                'name': 'fruit_salad_4.jpg',
                'caption': 'Fresh fruit platter',
                'color': '#FA8072'
            },
            {
                'name': 'cheesecake_1.jpg',
                'caption': 'New York cheesecake',
                'color': '#F0E68C'
            },
            {
                'name': 'cheesecake_2.jpg',
                'caption': 'Cheesecake with berries',
                'color': '#EEE8AA'
            },
            {
                'name': 'cheesecake_3.jpg',
                'caption': 'Cheesecake slice',
                'color': '#F0E68C'
            },
            {
                'name': 'cheesecake_4.jpg',
                'caption': 'Cheesecake close-up',
                'color': '#BDB76B'
            }
        ]

        created_count = 0
        for food in foods:
            # Clear existing images for this food
            FoodImage.objects.filter(food=food).delete()
            
            # Add 4 images for each food item
            food_images = [img for img in sample_images if food.name.lower().replace(' ', '_') in img['name']]
            
            if len(food_images) >= 4:
                selected_images = food_images[:4]
            else:
                # If no specific images found, use random ones
                selected_images = random.sample(sample_images, 4)
            
            for i, img_data in enumerate(selected_images):
                # Create a simple SVG image for demonstration
                svg_content = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg width="400" height="300" xmlns="http://www.w3.org/2000/svg">
    <rect width="400" height="300" fill="{img_data['color']}"/>
    <text x="200" y="150" font-family="Arial" font-size="20" fill="white" text-anchor="middle">
        {food.name}
    </text>
    <text x="200" y="180" font-family="Arial" font-size="12" fill="white" text-anchor="middle">
        Image {i+1}
    </text>
</svg>'''
                
                # Create FoodImage instance
                food_image = FoodImage(
                    food=food,
                    caption=img_data['caption'],
                    is_primary=(i == 0)  # First image is primary
                )
                
                # Save the SVG content as image
                food_image.image.save(
                    img_data['name'],
                    ContentFile(svg_content.encode('utf-8')),
                    save=True
                )
                
                created_count += 1
        
        self.stdout.write(
            self.style.SUCCESS(f'Successfully created {created_count} sample images for {foods.count()} food items')
        )
