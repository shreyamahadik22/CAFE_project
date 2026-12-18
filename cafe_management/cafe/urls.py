from django.urls import path

from . import views

urlpatterns = [
    path('', views.cafe_details, name='cafe-details'),
    path('cafes/', views.cafe_list, name='cafe-list'),
    path('cafes/add/', views.cafe_add, name='cafe-add'),
    path('cafes/<int:pk>/', views.cafe_page, name='cafe-page'),
    path('cafes/<int:pk>/update/', views.cafe_update, name='cafe-update'),
    path('cafes/<int:pk>/delete/', views.cafe_delete, name='cafe-delete'),
]
