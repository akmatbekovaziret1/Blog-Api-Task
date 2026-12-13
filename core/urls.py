from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

from core.yasg import urlpatterns_yasg


urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include(urlpatterns_yasg)),
    path("ckeditor5/", include("django_ckeditor_5.urls")),
    path("i18n/", include("django.conf.urls.i18n")),

    path("api/users/", include("app.users.urls")),
    path("api/blog/", include("app.blog.urls")),
]


if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT,
    )