from django.urls import path
from .views import UsuarioView

urlpatterns = [
    path('usuarios/', UsuarioView.as_view()),
    path('usuarios/<str:email>/', UsuarioView.as_view(), name='usuario-email')
]