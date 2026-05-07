# FoodHub Restaurant Management System

A comprehensive Django-based restaurant management system that combines e-commerce, booking, and delivery functionalities.

## Features

### 🍔 Food Ordering
- **Menu Management**: Display food items with images, prices, and descriptions
- **Categories**: Organize food into Meals, Drinks, and Desserts
- **Search & Filter**: Search for specific items and filter by category
- **Add to Cart**: Easy cart management with quantity controls
- **Responsive Design**: Beautiful mobile-friendly UI with Tailwind CSS

### 🛒 Shopping Cart
- **Session-based Cart**: Works for both logged-in and guest users
- **Real-time Updates**: Add, update, or remove items instantly
- **Price Calculation**: Automatic total calculation
- **Persistent Cart**: Cart items saved across sessions for logged-in users

### 💳 Payment Integration
- **Multiple Payment Methods**: Support for M-Pesa, Card payments, and Cash
- **Secure Processing**: Built-in security measures for payment handling
- **Transaction Tracking**: Complete payment history and status tracking

### 🪑 Table Reservations
- **Online Booking**: Easy table reservation system
- **Availability Checking**: Real-time availability for dates and times
- **Guest Management**: Support for different party sizes
- **Special Requests**: Option to add dietary requirements or special notes

### 🚚 Delivery System
- **Location-based Delivery**: Multiple delivery areas with different fees
- **Delivery Tracking**: Track order status in real-time
- **Fee Calculation**: Automatic delivery fee based on location
- **Time Estimation**: Estimated delivery time for each area

### 👤 User Management
- **Registration & Login**: Secure user authentication
- **Profile Management**: User profiles with contact information
- **Order History**: Complete order history for each user
- **Address Book**: Save multiple delivery addresses

## System Architecture

### Django Apps Structure
```
restaurant_app/
├── users/            # Authentication and profiles
├── menu/             # Food & drinks management
├── cart/             # Shopping cart functionality
├── orders/           # Order processing and management
├── payments/         # Payment processing
├── reservations/     # Table booking system
└── delivery/         # Delivery management
```

### Database Models
- **Food**: Menu items with categories, pricing, and images
- **Cart/CartItem**: Shopping cart management
- **Order/OrderItem**: Order processing and tracking
- **Reservation**: Table reservations with availability
- **Delivery**: Delivery system with location tracking
- **Payment**: Payment processing and transaction history

## Technology Stack

- **Backend**: Django 5.2.7 with Python
- **Frontend**: HTML5, Tailwind CSS, Font Awesome
- **Database**: SQLite (development), PostgreSQL (production ready)
- **Image Handling**: Pillow for image uploads
- **Authentication**: Django's built-in auth system

## Installation & Setup

### Prerequisites
- Python 3.8+
- Django 5.2+
- Pillow (for image handling)

### Quick Start
1. Clone the repository
2. Install dependencies: `pip install -r requirements.txt`
3. Run migrations: `python manage.py migrate`
4. Create superuser: `python manage.py createsuperuser`
5. Load sample data: `python create_sample_data.py`
6. Start server: `python manage.py runserver`

### Admin Access
- URL: `/admin/`
- Username: `food789`
- Password: `food***`

## Key Features Implementation

### 🎨 Beautiful UI/UX
- **Modern Design**: Clean, professional interface with Tailwind CSS
- **Responsive Layout**: Works perfectly on all devices
- **Interactive Elements**: Smooth animations and hover effects
- **User-friendly Navigation**: Intuitive menu structure

### 🔒 Security Features
- **CSRF Protection**: Built-in Django security
- **Input Validation**: Comprehensive form validation
- **User Authentication**: Secure login/registration system
- **Data Protection**: Safe handling of user information

### 📊 Admin Management
- **Django Admin**: Full admin interface for content management
- **Order Management**: Track and manage all orders
- **Menu Management**: Easy food item updates
- **User Management**: View and manage user accounts

## Sample Data

The system comes with pre-populated sample data:
- **15 Food Items**: Including meals, drinks, and desserts
- **3 Categories**: Meals, Drinks, Desserts
- **5 Delivery Areas**: Nairobi locations with different fees
- **11 Restaurant Tables**: Various sizes and locations

## Future Enhancements

### Payment Integration
- **M-Pesa Integration**: Full STK Push implementation
- **Flutterwave**: Card and mobile money payments
- **Payment Webhooks**: Real-time payment status updates

### Advanced Features
- **Order Tracking**: Real-time GPS tracking
- **Loyalty Program**: Customer rewards system
- **Analytics Dashboard**: Sales and customer insights
- **Mobile App**: React Native mobile application

### Production Ready
- **PostgreSQL**: Production database setup
- **Redis**: Session and caching management
- **Docker**: Containerized deployment
- **Cloud Deployment**: AWS/Azure deployment guides

## Contributing

This project is designed as a comprehensive restaurant management solution and can be extended with additional features based on specific requirements.

## License

This project is open-source and available for educational and commercial use.

---

**Built with ❤️ using Django and Tailwind CSS**
