from django.urls import path
from .views import (
    HomeListView, HomeDetailView,
    HomeCreateView, HomeUpdateView, HomeDeleteView
)

urlpatterns = [
    path('', HomeListView.as_view(), name='home_list'),
    path('add/', HomeCreateView.as_view(), name='home_add'),
    path('<int:pk>/', HomeDetailView.as_view(), name='home_detail'),
    path('<int:pk>/edit/', HomeUpdateView.as_view(), name='home_update'),
    path('<int:pk>/delete/', HomeDeleteView.as_view(), name='home_delete'),
]
