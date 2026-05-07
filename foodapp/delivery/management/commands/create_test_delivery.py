from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from orders.models import Order, OrderItem
from delivery.models import Delivery
from menu.models import Food
from decimal import Decimal

class Command(BaseCommand):
    help = 'Create test delivery data'

    def handle(self, *args, **options):
        # Get or create a test user
        user, created = User.objects.get_or_create(
            username='testuser',
            defaults={
                'email': 'test@example.com',
                'first_name': 'Test',
                'last_name': 'User'
            }
        )

        # Create a test order if it doesn't exist
        order, created = Order.objects.get_or_create(
            user=user,
            order_type='delivery',
            defaults={
                'total_price': Decimal('1500.00'),
                'final_price': Decimal('1650.00'),  # Including delivery
                'status': 'confirmed'
            }
        )

        if created:
            # Add some food items
            food1 = Food.objects.filter(available=True).first()
            if food1:
                OrderItem.objects.create(
                    order=order,
                    food=food1,
                    quantity=2,
                    price=food1.price
                )

        # Create a delivery if it doesn't exist
        delivery, created = Delivery.objects.get_or_create(
            order=order,
            defaults={
                'address': '123 Test Street, Nairobi, Kenya',
                'phone_number': '+254712345678',
                'delivery_fee': Decimal('150.00'),
                'status': 'on_the_way',
                'estimated_time': '00:30:00',
                'delivery_notes': 'Please call when arriving'
            }
        )

        self.stdout.write(
            self.style.SUCCESS(f'Created delivery #{delivery.id} for order #{order.id}')
        )
        self.stdout.write(f'Access it at: http://localhost:8000/delivery/delivery/{delivery.id}/')
        self.stdout.write(f'Track it at: http://localhost:8000/delivery/track/{delivery.id}/')
