from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('apply/', views.apply_account, name='apply_account'),
    path('webhook-receiver/', views.webhook_receiver, name='webhook_receiver'),
]
