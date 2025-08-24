"""
URL configuration for gestion_tracteurs project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from base.views import accueil
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView


from users.views import MeView
from tracteurs.views import TracteurViewSet
from demandes.views import DemandeCreateView
from pannes.views import PanneViewSet
from gps.views import TraceGPSViewSet
from users.me.views import current_user
from django.contrib.auth import views as auth_views


router = DefaultRouter()
router.register(r'tracteurs', TracteurViewSet)
router.register(r'pannes', PanneViewSet)
router.register(r'gps', TraceGPSViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', accueil),  # Page d'accueil
    path('api/', include(router.urls)),
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('users/me/', MeView.as_view(), name='me-view'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/demandes/', include('demandes.urls')),
    path('api/users/', include('users.urls')),
    path('demandes/', include('demandes.urls')),
    path('accounts/login/', auth_views.LoginView.as_view(), name='login'),
]
