from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from orders.models import Order
from .models import DeliveryArea

def delivery_areas(request):
    areas = DeliveryArea.objects.filter(is_available=True)
    return render(request, 'delivery/delivery_areas.html', {'areas': areas})

def delivery_detail(request, delivery_id):
    from .models import Delivery
    delivery = get_object_or_404(Delivery, id=delivery_id)
    return render(request, 'delivery/delivery_detail.html', {'delivery': delivery})

def track_delivery(request, delivery_id):
    from .models import Delivery
    delivery = get_object_or_404(Delivery, id=delivery_id)
    return render(request, 'delivery/track_delivery_simple.html', {'delivery': delivery})
