from django.urls import path
from . import views

urlpatterns = [
    path('', views.number_plate_search_view, name='home'),  # handles '/'
    path('search/', views.number_plate_search_view, name='plate_search'),
]
