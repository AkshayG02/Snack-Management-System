from django.urls import path
from . import views

urlpatterns = [
    path('menu/', views.menu_view, name='snack_menu'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('add/', views.add_snack, name='add_snack'),
    path('edit<int:pk>/', views.edit_snacks, name='edit_snack'),    
    path('delete<int:pk>/', views.delete_snack, name='delete_snack'),    
    path('live/', views.live_status_view, name='live_status'),
    path('orders/', views.order_dashboard, name='order_dashboard'),
    path('orders/<int:pk>/update/<str:new_status>/', views.update_order_status, name='update_order_status'),
    path('place-order/<int:snack_id>/', views.place_order, name='place_order'),
    path('register/', views.register_view, name='register'),
]
