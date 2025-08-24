from django.urls import path
from .views import MeView
from .views import MeView, CreateUserByRoleView

urlpatterns = [
    path('me/', MeView.as_view(), name='me'),
    path('create/', CreateUserByRoleView.as_view(), name='create-user-by-role'),
]
