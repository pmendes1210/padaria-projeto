from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

admin.site.site_header = "Padaria Pão Dourado - Administração"
admin.site.site_title = "Pão Dourado"
admin.site.index_title = "Painel de gestão"

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("produtos.urls")),
]

# Em desenvolvimento, serve as imagens enviadas pelo admin.
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
