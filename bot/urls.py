from django.urls import path, include
from . import views


app_name = 'bot'

urlpatterns = [
    path('',views.menu, name='menu'),
    path("chat/", views.chat, name="chat"),

    
]