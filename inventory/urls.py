# inventory/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('facilities/', views.facility_list, name='facility_list'),
    path('facilities/<int:id>/', views.facility_detail, name='facility_detail'),
    path('assets/', views.asset_list, name='asset_list'),
]
