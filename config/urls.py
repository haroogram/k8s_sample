"""
URL configuration for config project.
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from member_board.views import upload_view
from config.health import livez, readyz

urlpatterns = [
    path('admin/', admin.site.urls),
    path('livez', livez),
    path('readyz', readyz),
    path('upload/', upload_view),
    path('', include('config.home_urls')),
    path('accounts/', include('accounts.urls')),
    path('guest/', include('guest_board.urls')),
    path('board/', include('member_board.urls')),
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
