from django.urls import path

from . import views

app_name = "payment"

urlpatterns = [
    path('', views.CartView, name='cart'),
    path('mtnmomo/', views.mtn_momo, name='mtn_momo'),
    path('orange/', views.orange, name='orange'),
    path('mtn/', views.mtn, name='mtn'),
    path('bitcn/', views.bitcn, name='bitcn'),
]
