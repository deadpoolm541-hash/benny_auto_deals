from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('add/', views.add_requirement, name='add_requirement'),
    path('edit/<int:pk>/', views.edit_requirement, name='edit_requirement'),
    path('fulfill/<int:pk>/', views.mark_fulfilled, name='mark_fulfilled'),
]
