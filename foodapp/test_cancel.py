from reservations.models import Reservation
from django.contrib.auth.models import User

# Get testuser and their reservations
user = User.objects.get(username='testuser')
reservations = Reservation.objects.filter(user=user)

print('Testing cancel functionality:')
for res in reservations:
    print(f'Reservation #{res.id}: {res.status} - Can cancel: {res.status in ["pending", "confirmed"]}')
    if res.status in ['pending', 'confirmed']:
        print(f'  -> Can cancel reservation #{res.id}')
        print(f'  -> Cancel URL: http://localhost:8000/reservations/cancel-reservation/{res.id}/')
    else:
        print(f'  -> Cannot cancel reservation #{res.id} (status: {res.status})')
