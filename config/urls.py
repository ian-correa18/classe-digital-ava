# config/urls.py

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from usuarios import views as usuarios_views
from django.views.generic import RedirectView
from django.views.generic import TemplateView

urlpatterns = [
    # 1. Redireciona a página inicial ('') para a lista de cursos
    path('', RedirectView.as_view(pattern_name='lista_cursos'), name='home'),
    
    path('admin/', admin.site.urls),
    
    # 2. URLs de Usuários
    path('contas/cadastro/', usuarios_views.cadastro, name='cadastro'),
    # ESTA ERA A LINHA QUE FALTAVA:
    path('contas/perfil/', usuarios_views.perfil, name='perfil'),
    
    # 3. URLs de Autenticação (Login/Logout)
    path('contas/', include('django.contrib.auth.urls')),
    
    # 4. URLs dos nossos Apps
    path('cursos/', include('cursos.urls')),
    path('', include('atividades.urls')),

    # 5. Rota para o Service Worker (PWA)
    path('serviceworker.js', TemplateView.as_view(
        template_name="serviceworker.js", 
        content_type="application/javascript"
    ), name='serviceworker'),
]

# Configuração para servir arquivos de mídia em desenvolvimento
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)