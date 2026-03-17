from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from productos.views import ProductoViewSet
from django.conf import settings
from django.conf.urls.static import static

# 1. Configurar el router
router = DefaultRouter()
router.register(r'productos', ProductoViewSet)

# 2. Definir la lista base de urlpatterns
urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
]

# 3. Solo después de definirla, concatenar los archivos estáticos/media
if settings.DEBUG: # Es buena práctica envolver esto en un check de DEBUG
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    