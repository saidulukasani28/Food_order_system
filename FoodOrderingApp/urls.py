from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name='menu'),

    path('cart/', views.cart, name='cart'),

    path('cart/add/<int:id>/', views.add_to_cart, name='add_to_cart'),

    path(
        'cart/remove/<int:id>/',
        views.remove_from_cart,
        name='remove_from_cart'
    ),

    path(
        'cart/update/<int:id>/',
        views.update_cart,
        name='update_cart'
    ),

    path(
        'place-order/',
        views.place_order,
        name='place_order'
    ),

    path(
        'orders/',
        views.order_history,
        name='order_history'
    ),
]