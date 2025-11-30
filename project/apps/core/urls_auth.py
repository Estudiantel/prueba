from django.urls import path
from .views import LoginView, LogoutView, ChangePasswordView

urlpatterns = [
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('cambiar-contrasena/', ChangePasswordView.as_view(), name='change_password'),
]
