from django.urls import path

from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('catalog/', views.catalog, name='catalog'),
    path('register/', views.RegisterView.as_view(), name='register'),
    path('login/', views.UserLoginView.as_view(), name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('cart/', views.cart_view, name='cart'),
    path('cart/add/<int:pk>/', views.cart_add, name='cart_add'),
    path('cart/update/<int:pk>/', views.cart_update, name='cart_update'),
    path('cart/remove/<int:pk>/', views.cart_remove, name='cart_remove'),
    path('cart/clear/', views.cart_clear, name='cart_clear'),
    path('checkout/', views.checkout, name='checkout'),
    path('orders/', views.orders_list, name='orders_list'),
    path('clothes/', views.ClothesListView.as_view(), name='clothes_list'),
    path('clothes/create/', views.ClothesCreateView.as_view(), name='clothes_create'),
    path('clothes/<int:pk>/', views.ClothesDetailView.as_view(), name='clothes_detail'),
    path('clothes/<int:pk>/edit/', views.ClothesUpdateView.as_view(), name='clothes_update'),
    path('clothes/<int:pk>/delete/', views.ClothesDeleteView.as_view(), name='clothes_delete'),
]
