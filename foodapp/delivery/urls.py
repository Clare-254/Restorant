from django.urls import path
from . import views

app_name = 'delivery'

urlpatterns = [
    path('areas/', views.delivery_areas, name='delivery_areas'),
    path('delivery/<int:delivery_id>/', views.delivery_detail, name='delivery_detail'),
    path('track/<int:delivery_id>/', views.track_delivery, name='track_delivery'),
]
