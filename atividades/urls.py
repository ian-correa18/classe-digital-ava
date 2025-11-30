from django.urls import path
from . import views

urlpatterns = [
    # --- PRESENÇA ---
    path('curso/<int:curso_id>/presenca/', views.marcar_presenca, name='marcar_presenca'),
    path('curso/<int:curso_id>/marcar-minha-presenca/', views.aluno_marcar_presenca, name='aluno_marcar_presenca'),
    
    # --- TAREFAS ---
    path('curso/<int:curso_id>/criar-tarefa/', views.criar_tarefa, name='criar_tarefa'),
    path('curso/<int:curso_id>/tarefa/<int:tarefa_id>/', views.detalhe_tarefa, name='detalhe_tarefa'),
    path('curso/<int:curso_id>/tarefa/<int:tarefa_id>/correcao/', views.painel_correcao, name='painel_correcao'),
    
    # A rota do Quiz foi removida daqui
]