from django.urls import path
from . import views

urlpatterns = [
    path('', views.index),  # /demo/ → demo app
]
