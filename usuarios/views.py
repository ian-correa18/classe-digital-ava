from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import CustomUserCreationForm
from atividades.models import Presenca
from .models import Usuario
from collections import defaultdict # Vamos usar isto para agrupar

def cadastro(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Conta criada com sucesso! Por favor, faça o login.')
            return redirect('login')
    else:
        form = CustomUserCreationForm()
    
    return render(request, 'registration/cadastro.html', {'form': form})


@login_required
def perfil(request):
    usuario = request.user
    
    # --- LÓGICA DE AGRUPAMENTO CORRIGIDA E OTIMIZADA ---
    
    # 1. Busca todos os cursos em que o aluno está matriculado.
    cursos_do_aluno = usuario.cursos_matriculados.all()
    
    # 2. Busca todo o histórico de presença de uma só vez,
    #    já trazendo os dados do curso junto (select_related)
    historico_geral = Presenca.objects.filter(
        aluno=usuario
    ).select_related('curso').order_by('-data')
    
    # 3. Agrupa o histórico em Python (muito mais rápido)
    historico_agrupado_dict = defaultdict(list)
    for registro in historico_geral:
        historico_agrupado_dict[registro.curso].append(registro)

    # 4. Prepara a lista final para o template
    historico_agrupado = []
    total_presencas_geral = 0
    total_faltas_geral = 0
    
    # Itera sobre os cursos do aluno (para garantir que mesmo cursos sem presença apareçam)
    for curso in cursos_do_aluno:
        # Pega os registos já agrupados do dicionário
        registos_do_curso = historico_agrupado_dict.get(curso, [])
        
        presencas_no_curso = sum(1 for reg in registos_do_curso if reg.presente)
        faltas_no_curso = len(registos_do_curso) - presencas_no_curso
        
        total_presencas_geral += presencas_no_curso
        total_faltas_geral += faltas_no_curso
        
        historico_agrupado.append({
            'curso': curso,
            'registos': registos_do_curso,
            'total_presencas': presencas_no_curso,
            'total_faltas': faltas_no_curso
        })
    # --- FIM DA NOVA LÓGICA ---

    contexto = {
        'usuario': usuario,
        'historico_agrupado': historico_agrupado,
        'total_presencas_geral': total_presencas_geral,
        'total_faltas_geral': total_faltas_geral
    }
    
    return render(request, 'registration/perfil.html', contexto)