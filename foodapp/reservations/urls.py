from django.urls import path
from . import views

app_name = 'reservations'

urlpatterns = [
    path('', views.reservation_create, name='reservation_create'),
    path('my-reservations/', views.reservation_list, name='reservation_list'),
    path('reservation/<int:pk>/', views.reservation_detail, name='reservation_detail'),
    path('cancel-reservation/<int:reservation_id>/', views.cancel_reservation, name='cancel_reservation'),
    path('clear-cancelled-reservations/', views.clear_cancelled_reservations, name='clear_cancelled_reservations'),
]
