from django.urls import path
from .views import (HomePageView, AboutPageView, ProductListView, ProductDetailView, ProductCreateView,
                    ProductUpdateView, ProductDeleteView, LivingPageView, DepartedPageView,
                    ContactPageView, CartPageView, HeartPageView, BuyNotificationView,)

urlpatterns = [
    path('', HomePageView.as_view(), name='home'),
    path('Living/', LivingPageView.as_view(), name='Living'),
    path('departed/', DepartedPageView.as_view(), name='departed'),
    path('contact/', ContactPageView.as_view(), name='contact'),
    path('about/', AboutPageView.as_view(), name='about'),
    path('cart/', CartPageView.as_view(), name='cart'),
    path('heart/', HeartPageView.as_view(), name='heart'),
    path('products/',  ProductListView.as_view(), name='products'),
    path('products/<int:pk>', ProductDetailView.as_view(), name='product_detail'),
    path('products/create', ProductCreateView.as_view(), name='product_create'),
    path('products/<int:pk>/edit', ProductUpdateView.as_view(), name='product_update'),
    path('products/<int:pk>/delete/', ProductDeleteView.as_view(), name='product_delete'),
    path('buy-notification/', BuyNotificationView.as_view(), name='buy_notification'),

]