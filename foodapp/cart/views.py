from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from menu.models import Food
from .cart import Cart

def cart_detail(request):
    cart = Cart(request)
    return render(request, 'cart/cart_detail.html', {'cart': cart})

def cart_add(request, food_id):
    cart = Cart(request)
    food = get_object_or_404(Food, id=food_id)
    
    if request.method == 'POST':
        quantity = int(request.POST.get('quantity', 1))
        override_quantity = request.POST.get('override', False)
        
        if food.available:
            cart.add(food=food, quantity=quantity, override_quantity=override_quantity)
            messages.success(request, f'{food.name} added to cart!')
        else:
            messages.error(request, 'This item is currently unavailable.')
    
    return redirect('menu:food_detail', pk=food_id)

def cart_remove(request, food_id):
    cart = Cart(request)
    food = get_object_or_404(Food, id=food_id)
    cart.remove(food)
    messages.success(request, f'{food.name} removed from cart!')
    return redirect('cart:cart_detail')
