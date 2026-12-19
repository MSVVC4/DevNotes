from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.http import FileResponse
from django.urls import include, path, re_path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/v1/posts/', include('apps.posts.api.v1.urls')),
    path('api/v1/authentication/', include('apps.authentication.api.v1.urls')),
]

# Local coursework build: Django and the compiled Vue application use one port.
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    dist = settings.FRONTEND_DIR
    if (dist / 'index.html').is_file():
        def home(request):
            return FileResponse((dist / 'index.html').open('rb'), content_type='text/html')

        def mark(request):
            return FileResponse((dist / 'mark.svg').open('rb'), content_type='image/svg+xml')

        urlpatterns += static('/assets/', document_root=dist / 'assets')
        urlpatterns += [
            path('mark.svg', mark),
            re_path(r'^(?:about|blog(?:/post/[0-9]+)?)?/?$', home),
        ]
