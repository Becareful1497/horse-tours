from django.urls import path
from . import views

app_name = 'horse_tours'

urlpatterns = [
    path('', views.TourListView.as_view(), name='tour_list'),
    path('<int:pk>/', views.TourDetailView.as_view(), name='tour_detail'),
    path('create/', views.TourCreateView.as_view(), name='tour_create'),
    path('<int:pk>/update/', views.TourUpdateView.as_view(), name='tour_update'),
    path('<int:pk>/delete/', views.TourDeleteView.as_view(), name='tour_delete'),
]
