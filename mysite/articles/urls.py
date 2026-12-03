from django.urls import path
from . import views

urlpatterns = [
    path('articles/', views.article_list, name='list'),
    path('articles/create/', views.article_create, name='create'),
    path('articles/<int:id>/edit/', views.article_edit, name='edit'),
]