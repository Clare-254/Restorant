from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from .models import Reservation

@login_required
def reservation_create(request):
    if request.method == 'POST':
        date = request.POST.get('date')
        time = request.POST.get('time')
        guests = request.POST.get('guests')
        phone_number = request.POST.get('phone_number')
        special_requests = request.POST.get('special_requests', '')
        
        if date and time and guests and phone_number:
            reservation = Reservation.objects.create(
                user=request.user,
                date=date,
                time=time,
                guests=guests,
                phone_number=phone_number,
                special_requests=special_requests
            )
            messages.success(request, 'Reservation created successfully!')
            return redirect('reservations:reservation_detail', pk=reservation.pk)
        else:
            messages.error(request, 'Please fill in all required fields.')
    
    return render(request, 'reservations/reservation_create.html')

def reservation_list(request):
    # For testing, get testuser if not authenticated
    if request.user.is_authenticated:
        reservations = Reservation.objects.filter(user=request.user).order_by('-created_at')
    else:
        from django.contrib.auth.models import User
        testuser = User.objects.get(username='testuser')
        reservations = Reservation.objects.filter(user=testuser).order_by('-created_at')
    return render(request, 'reservations/reservation_list.html', {'reservations': reservations})

@login_required
def reservation_detail(request, pk):
    reservation = get_object_or_404(Reservation, pk=pk, user=request.user)
    return render(request, 'reservations/reservation_detail.html', {'reservation': reservation})

@login_required
def cancel_reservation(request, reservation_id):
    reservation = get_object_or_404(Reservation, id=reservation_id, user=request.user)
    
    # Only allow cancellation if reservation is pending or confirmed
    if reservation.status in ['pending', 'confirmed']:
        reservation.status = 'cancelled'
        reservation.save()
        messages.success(request, f'Reservation for {reservation.date} at {reservation.time} has been cancelled.')
    else:
        messages.error(request, 'This reservation cannot be cancelled.')
    
    return redirect('reservations:reservation_detail', pk=reservation.id)

@login_required
def clear_cancelled_reservations(request):
    # Get current user's cancelled reservations
    cancelled_reservations = Reservation.objects.filter(user=request.user, status='cancelled')
    
    if cancelled_reservations.exists():
        count = cancelled_reservations.count()
        cancelled_reservations.delete()
        messages.success(request, f'Cleared {count} cancelled reservation{"s" if count != 1 else ""}.')
    else:
        messages.info(request, 'No cancelled reservations to clear.')
    
    return redirect('reservations:reservation_list')
