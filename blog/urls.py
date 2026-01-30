from django.urls import path
from . import views

urlpatterns = [
    path('monblog/', views.monblog , name='monblog'),  
    path('<int:blog_id>/', views.detail , name='detail'), 
]

