"""
URL configuration for felcora project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from django.conf.urls.i18n import i18n_patterns
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from core.views import home

# URLs globales (accessibles sans préfixe de langue)
urlpatterns = [
    path('i18n/', include('django.conf.urls.i18n')),  # ✅ Correct pour set_language
    path('', home, name='home_root'),  # ← `/` affiche la langue par défaut (détectée par le navigateur)
]

# URLs préfixées par langue (ex: /fr/, /en/, /it/)
urlpatterns += i18n_patterns(
    path('admin/', admin.site.urls),
    path('', home, name='home'),  # ✅ Page d'accueil accessible via /fr/, /en/, /it/
    path('accounts/', include('django.contrib.auth.urls')),  # ✅ URLs d'authentification (login, logout, etc.)
    path('spaces/', include('core.urls', namespace='core')),  # ✅ URLs de ton app core
    # API (accessibles via /fr/api/, /en/api/, etc.)
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
)
