"""
URL configuration for learning_log project.

The urlpatterns list routes URLs to views.
"""

from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("learning_logs.urls")),
]