from django.urls import path
from . import views

app_name = 'bot_manager'

urlpatterns = [
    path('disparar/', views.disparar_mensagem, name='disparar_mensagem'),
]