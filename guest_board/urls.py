from django.urls import path
from . import views

app_name = 'guest_board'

urlpatterns = [
    path('', views.GuestPostListView.as_view(), name='list'),
    path('new/', views.guest_post_create, name='create'),
    path('<int:pk>/', views.guest_post_detail, name='detail'),
    path('<int:pk>/edit/', views.guest_post_edit, name='edit'),
    path('<int:pk>/delete/', views.guest_post_delete, name='delete'),
]
