from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('api/get_events/', views.get_events, name='get_events'),
    path('api/update_event/', views.update_event, name='update_event'),
    path('api/delete_event/', views.delete_event, name='delete_event'),
]
