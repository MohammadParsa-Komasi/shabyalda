from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('hafez-fal/', views.get_hafez_fal, name='get_hafez_fal'),
    path('get-item/<int:item_id>/', views.get_item_detail, name='get_item_detail'),
]
