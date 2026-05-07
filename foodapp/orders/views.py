from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from cart.cart import Cart
from menu.models import Food
from .models import Order, OrderItem

@login_required
def checkout(request):
    cart = Cart(request)
    
    if not cart:
        messages.error(request, 'Your cart is empty!')
        return redirect('cart:cart_detail')
    
    if request.method == 'POST':
        order_type = request.POST.get('order_type', 'pickup')
        
        with transaction.atomic():
            # Create order
            order = Order.objects.create(
                user=request.user,
                order_type=order_type,
                total_price=cart.get_total_price(),
                status='pending'
            )
            
            # Create order items
            for item in cart:
                OrderItem.objects.create(
                    order=order,
                    food=item['food'],
                    quantity=item['quantity'],
                    price=item['price']
                )
            
            # Clear cart
            cart.clear()
            
            messages.success(request, 'Order placed successfully!')
            return redirect('orders:order_success', order_id=order.id)
    
    return render(request, 'orders/checkout.html', {'cart': cart})

@login_required
def order_success(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    return render(request, 'orders/order_success.html', {'order': order})

@login_required
def order_list(request):
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'orders/order_list.html', {'orders': orders})

@login_required
def order_detail(request, pk):
    order = get_object_or_404(Order, pk=pk, user=request.user)
    return render(request, 'orders/order_detail.html', {'order': order})

@login_required
def cancel_order(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    
    # Only allow cancellation if order is pending
    if order.status == 'pending':
        order.status = 'cancelled'
        order.save()
        messages.success(request, f'Order #{order.id} has been cancelled.')
    else:
        messages.error(request, 'This order cannot be cancelled.')
    
    return redirect('orders:order_detail', pk=order.id)

@login_required
def clear_cancelled_orders(request):
    # Delete all cancelled orders for the user
    cancelled_orders = Order.objects.filter(user=request.user, status='cancelled')
    count = cancelled_orders.count()
    
    if count > 0:
        cancelled_orders.delete()
        messages.success(request, f'Cleared {count} cancelled order{"s" if count != 1 else ""}.')
    else:
        messages.info(request, 'No cancelled orders to clear.')
    
    return redirect('orders:order_list')
