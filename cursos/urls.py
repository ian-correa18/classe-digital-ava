from django.urls import path
from . import views

urlpatterns = [
    # URLs originais do Curso
    path('', views.lista_cursos, name='lista_cursos'),
    path('<int:curso_id>/', views.detalhe_curso, name='detalhe_curso'),

    # --- NOVAS URLS DO FÓRUM ---
    # URL para criar uma nova dúvida
    path('<int:curso_id>/novo-topico/', views.criar_topico, name='criar_topico'),
    
    # URL para ver uma dúvida específica e as suas respostas
    path('<int:curso_id>/topico/<int:topico_id>/', views.detalhe_topico, name='detalhe_topico'),

    path('<int:curso_id>/declaracao/', views.gerar_declaracao, name='gerar_declaracao'),

    # Adicione esta linha
path('<int:curso_id>/tutor-ia/', views.tutor_ia, name='tutor_ia'),
]