from django.urls import path
from . import views

app_name = 'member_board'

urlpatterns = [
    path('', views.MemberPostListView.as_view(), name='list'),
    path('new/', views.member_post_create, name='create'),
    path('<int:pk>/', views.member_post_detail, name='detail'),
    path('<int:pk>/edit/', views.member_post_edit, name='edit'),
    path('<int:pk>/delete/', views.member_post_delete, name='delete'),
]
