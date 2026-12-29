from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from faculty.pwa import service_worker

urlpatterns = [
    path('admin/', admin.site.urls),
    path('service-worker.js', service_worker, name='service_worker'),
    path('', include('faculty.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
