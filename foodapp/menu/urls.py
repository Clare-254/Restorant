from django.urls import path
from . import views

app_name = 'menu'

urlpatterns = [
    path('', views.food_list, name='food_list'),
    path('menu/', views.food_list, name='food_list_alt'),
    path('food/<int:pk>/', views.food_detail, name='food_detail'),
    path('category/<str:category>/', views.food_by_category, name='food_by_category'),
]
