"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
"""

from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views

urlpatterns = [
    # Admin de Django (aplicación pre-instalada)
    path('admin/', admin.site.urls),

    # Login estándar de django.contrib.auth
    path('accounts/login/', auth_views.LoginView.as_view(), name='login'),

    # CRUD completo de productos (app "productos")
    path('productos/', include('productos.urls')),
]