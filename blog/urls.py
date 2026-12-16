from django.urls import path #function that creates url
from . import views

urlpatterns = [
    path("", views.blog, name = 'blog'),
    path('post/<int:id>/', views.post_detail, name = 'post')
    
]