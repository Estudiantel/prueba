from django.contrib import admin
from django.urls import path, include
from apps.core import views as core_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', core_views.IndexView.as_view(), name='index'),
    path('auth/', include('apps.core.urls_auth')),
    path('dashboard/', core_views.DashboardView.as_view(), name='dashboard'),
    path('academico/', include('apps.academico.urls')),
]
