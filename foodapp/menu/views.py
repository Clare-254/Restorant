from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from .models import Food, Category
from cart.cart import Cart

def food_list(request):
    cart = Cart(request)
    foods = Food.objects.filter(available=True)
    categories = Category.objects.all()
    
    # Search functionality
    query = request.GET.get('q')
    if query:
        foods = foods.filter(
            Q(name__icontains=query) | 
            Q(description__icontains=query)
        )
    
    # Category filter
    category_filter = request.GET.get('category')
    if category_filter:
        foods = foods.filter(category=category_filter)
    
    context = {
        'foods': foods,
        'categories': categories,
        'cart': cart,
        'query': query,
        'selected_category': category_filter,
    }
    return render(request, 'menu/food_list.html', context)

def food_detail(request, pk):
    cart = Cart(request)
    food = get_object_or_404(Food, pk=pk, available=True)
    related_foods = Food.objects.filter(
        category=food.category, 
        available=True
    ).exclude(pk=pk)[:3]
    
    context = {
        'food': food,
        'related_foods': related_foods,
        'cart': cart,
    }
    return render(request, 'menu/food_detail.html', context)

def food_by_category(request, category):
    cart = Cart(request)
    foods = Food.objects.filter(category=category, available=True)
    categories = Category.objects.all()
    
    context = {
        'foods': foods,
        'categories': categories,
        'selected_category': category,
        'cart': cart,
    }
    return render(request, 'menu/food_list.html', context)
