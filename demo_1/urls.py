from django.urls import path
from . import views

urlpatterns = [
    path('', views.demo),
    path('demo11', views.demo2),
]
