import os
import django

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'foodapp.settings')
django.setup()

from menu.models import Food, Category
from delivery.models import DeliveryArea
from reservations.models import Table

def create_sample_data():
    print("Creating sample data...")
    
    # Create categories
    categories_data = [
        {'name': 'Meals', 'description': 'Main dishes and complete meals'},
        {'name': 'Drinks', 'description': 'Beverages and refreshments'},
        {'name': 'Desserts', 'description': 'Sweet treats and desserts'},
    ]
    
    for cat_data in categories_data:
        category, created = Category.objects.get_or_create(
            name=cat_data['name'],
            defaults={'description': cat_data['description']}
        )
        if created:
            print(f"Created category: {category.name}")
    
    # Create food items
    meals = [
        {'name': 'Chicken Burger', 'category': 'meals', 'price': 450.00, 'description': 'Juicy chicken patty with lettuce, tomato, and our special sauce on a fresh bun.'},
        {'name': 'Beef Steak', 'category': 'meals', 'price': 1200.00, 'description': 'Premium beef steak grilled to perfection, served with fries and vegetables.'},
        {'name': 'Grilled Chicken', 'category': 'meals', 'price': 650.00, 'description': 'Tender grilled chicken breast with herbs and spices, served with rice.'},
        {'name': 'Vegetarian Pizza', 'category': 'meals', 'price': 750.00, 'description': 'Fresh vegetables on our homemade pizza base with mozzarella cheese.'},
        {'name': 'Fish & Chips', 'category': 'meals', 'price': 550.00, 'description': 'Crispy fried fish with golden french fries and tartar sauce.'},
        {'name': 'Pasta Carbonara', 'category': 'meals', 'price': 580.00, 'description': 'Classic Italian pasta with creamy sauce, bacon, and parmesan cheese.'},
    ]
    
    drinks = [
        {'name': 'Fresh Orange Juice', 'category': 'drinks', 'price': 120.00, 'description': 'Freshly squeezed orange juice, rich in vitamin C.'},
        {'name': 'Mango Smoothie', 'category': 'drinks', 'price': 150.00, 'description': 'Creamy mango smoothie with real mango pieces.'},
        {'name': 'Iced Coffee', 'category': 'drinks', 'price': 180.00, 'description': 'Cold brewed coffee with ice and your choice of milk.'},
        {'name': 'Soda', 'category': 'drinks', 'price': 80.00, 'description': 'Refreshing soft drinks (Coke, Sprite, Fanta).'},
        {'name': 'Lemonade', 'category': 'drinks', 'price': 100.00, 'description': 'Fresh lemonade with mint leaves.'},
    ]
    
    desserts = [
        {'name': 'Chocolate Cake', 'category': 'desserts', 'price': 250.00, 'description': 'Rich chocolate cake with chocolate frosting.'},
        {'name': 'Ice Cream Sundae', 'category': 'desserts', 'price': 180.00, 'description': 'Vanilla ice cream with chocolate sauce and toppings.'},
        {'name': 'Fruit Salad', 'category': 'desserts', 'price': 150.00, 'description': 'Fresh seasonal fruits with honey dressing.'},
        {'name': 'Cheesecake', 'category': 'desserts', 'price': 280.00, 'description': 'New York style cheesecake with berry compote.'},
    ]
    
    all_foods = meals + drinks + desserts
    
    for food_data in all_foods:
        food, created = Food.objects.get_or_create(
            name=food_data['name'],
            defaults={
                'category': food_data['category'],
                'price': food_data['price'],
                'description': food_data['description'],
                'available': True
            }
        )
        if created:
            print(f"Created food: {food.name}")
    
    # Create delivery areas
    delivery_areas = [
        {'name': 'Nairobi CBD', 'description': 'Central Business District', 'delivery_fee': 100.00, 'estimated_time_minutes': 30},
        {'name': 'Westlands', 'description': 'Westlands area', 'delivery_fee': 150.00, 'estimated_time_minutes': 45},
        {'name': 'Karen', 'description': 'Karen and Langata area', 'delivery_fee': 200.00, 'estimated_time_minutes': 60},
        {'name': 'Kilimani', 'description': 'Kilimani area', 'delivery_fee': 120.00, 'estimated_time_minutes': 35},
        {'name': 'Eastlands', 'description': 'Eastlands area', 'delivery_fee': 180.00, 'estimated_time_minutes': 50},
    ]
    
    for area_data in delivery_areas:
        area, created = DeliveryArea.objects.get_or_create(
            name=area_data['name'],
            defaults={
                'description': area_data['description'],
                'delivery_fee': area_data['delivery_fee'],
                'estimated_time_minutes': area_data['estimated_time_minutes'],
                'is_available': True
            }
        )
        if created:
            print(f"Created delivery area: {area.name}")
    
    # Create restaurant tables
    tables = [
        {'table_number': 'T01', 'capacity': 2, 'location': 'Indoor'},
        {'table_number': 'T02', 'capacity': 2, 'location': 'Indoor'},
        {'table_number': 'T03', 'capacity': 4, 'location': 'Indoor'},
        {'table_number': 'T04', 'capacity': 4, 'location': 'Indoor'},
        {'table_number': 'T05', 'capacity': 6, 'location': 'Indoor'},
        {'table_number': 'T06', 'capacity': 8, 'location': 'Indoor'},
        {'table_number': 'P01', 'capacity': 2, 'location': 'Patio'},
        {'table_number': 'P02', 'capacity': 4, 'location': 'Patio'},
        {'table_number': 'P03', 'capacity': 6, 'location': 'Patio'},
        {'table_number': 'O01', 'capacity': 4, 'location': 'Outdoor'},
        {'table_number': 'O02', 'capacity': 6, 'location': 'Outdoor'},
    ]
    
    for table_data in tables:
        table, created = Table.objects.get_or_create(
            table_number=table_data['table_number'],
            defaults={
                'capacity': table_data['capacity'],
                'location': table_data['location']
            }
        )
        if created:
            print(f"Created table: {table.table_number}")
    
    print("Sample data creation completed!")
    print(f"Created {Category.objects.count()} categories")
    print(f"Created {Food.objects.count()} food items")
    print(f"Created {DeliveryArea.objects.count()} delivery areas")
    print(f"Created {Table.objects.count()} tables")

if __name__ == '__main__':
    create_sample_data()
