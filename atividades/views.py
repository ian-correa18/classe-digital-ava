from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from cursos.models import Curso
from usuarios.models import Usuario
from .models import Presenca, Atividade, Submissao
from datetime import date
from .forms import AtividadeForm, SubmissaoForm

# --- SISTEMA DE PRESENÇA ---

@login_required
def marcar_presenca(request, curso_id):
    curso = get_object_or_404(Curso, pk=curso_id)
    
    if request.user != curso.professor:
        messages.error(request, 'Você não tem permissão para realizar esta ação.')
        return redirect('detalhe_curso', curso_id=curso.id)

    alunos_matriculados = curso.alunos.all()
    data_hoje = date.today()

    if request.method == 'POST':
        alunos_presentes_ids = request.POST.getlist('presentes')
        for aluno in alunos_matriculados:
            esta_presente = str(aluno.id) in alunos_presentes_ids
            presenca, created = Presenca.objects.get_or_create(
                aluno=aluno,
                curso=curso,
                data=data_hoje
            )
            presenca.presente = esta_presente
            presenca.save()

        messages.success(request, 'Presença registrada com sucesso!')
        return redirect('detalhe_curso', curso_id=curso.id)
    
    registros_hoje_ids = Presenca.objects.filter(
        curso=curso, 
        data=data_hoje, 
        presente=True
    ).values_list('aluno_id', flat=True)

    contexto = {
        'curso': curso,
        'alunos': alunos_matriculados,
        'data_hoje': data_hoje,
        'presentes_ids': list(registros_hoje_ids) 
    }
    return render(request, 'atividades/marcar_presenca.html', contexto)

@login_required
def aluno_marcar_presenca(request, curso_id):
    curso = get_object_or_404(Curso, pk=curso_id)
    aluno = request.user
    data_hoje = date.today()

    if aluno not in curso.alunos.all():
        messages.error(request, 'Você não está matriculado neste curso.')
        return redirect('detalhe_curso', curso_id=curso.id)

    presenca, created = Presenca.objects.update_or_create(
        aluno=aluno,
        curso=curso,
        data=data_hoje,
        defaults={'presente': True}
    )

    if created:
        messages.success(request, 'Sua presença foi registrada com sucesso!')
    else:
        messages.info(request, 'Sua presença para hoje já estava registrada.')
    
    return redirect('detalhe_curso', curso_id=curso.id)


# --- SISTEMA DE TAREFAS ---

@login_required
def criar_tarefa(request, curso_id):
    curso = get_object_or_404(Curso, pk=curso_id)
    
    if request.user != curso.professor:
        messages.error(request, 'Você não tem permissão para esta ação.')
        return redirect('detalhe_curso', curso_id=curso.id)

    if request.method == 'POST':
        form = AtividadeForm(request.POST)
        if form.is_valid():
            tarefa = form.save(commit=False) 
            tarefa.curso = curso            
            tarefa.save()                   
            messages.success(request, 'Tarefa criada com sucesso!')
            return redirect('detalhe_curso', curso_id=curso.id)
    else:
        form = AtividadeForm()

    contexto = {
        'form': form,
        'curso': curso
    }
    return render(request, 'atividades/criar_tarefa.html', contexto)

@login_required
def detalhe_tarefa(request, curso_id, tarefa_id):
    tarefa = get_object_or_404(Atividade, pk=tarefa_id)
    aluno = request.user
    
    try:
        submissao_existente = Submissao.objects.get(aluno=aluno, atividade=tarefa)
    except Submissao.DoesNotExist:
        submissao_existente = None

    if request.method == 'POST':
        form = SubmissaoForm(request.POST, request.FILES)
        if form.is_valid():
            submissao_obj, created = Submissao.objects.update_or_create(
                aluno=aluno,
                atividade=tarefa,
                defaults={'arquivo_enviado': request.FILES['arquivo_enviado']}
            )
            
            if created:
                messages.success(request, 'Trabalho enviado com sucesso!')
            else:
                messages.info(request, 'O seu trabalho anterior foi substituído pelo novo envio.')
            
            return redirect('detalhe_tarefa', curso_id=curso_id, tarefa_id=tarefa_id)
    else:
        form = SubmissaoForm()

    contexto = {
        'tarefa': tarefa,
        'submissao': submissao_existente,
        'form': form,
        'curso': tarefa.curso 
    }
    return render(request, 'atividades/detalhe_tarefa.html', contexto)

@login_required
def painel_correcao(request, curso_id, tarefa_id):
    tarefa = get_object_or_404(Atividade, pk=tarefa_id)
    
    if request.user != tarefa.curso.professor:
        messages.error(request, 'Você não tem permissão para esta ação.')
        return redirect('detalhe_curso', curso_id=curso.id)

    if request.method == 'POST':
        aluno_id = request.POST.get('aluno_id')
        nota = request.POST.get('nota')
        feedback = request.POST.get('feedback')
        aluno = get_object_or_404(Usuario, id=aluno_id)

        submissao, created = Submissao.objects.get_or_create(
            aluno=aluno,
            atividade=tarefa
        )
        
        submissao.nota = nota if nota else None
        submissao.feedback = feedback
        submissao.save()
        
        messages.success(request, f'Nota do aluno {aluno.username} salva com sucesso.')
        return redirect('painel_correcao', curso_id=curso_id, tarefa_id=tarefa_id)

    alunos_do_curso = tarefa.curso.alunos.all()
    
    lista_para_correcao = []
    for aluno in alunos_do_curso:
        try:
            submissao = Submissao.objects.get(aluno=aluno, atividade=tarefa)
        except Submissao.DoesNotExist:
            submissao = None
        
        lista_para_correcao.append({
            'aluno': aluno,
            'submissao': submissao
        })

    contexto = {
        'tarefa': tarefa,
        'curso': tarefa.curso,
        'lista_para_correcao': lista_para_correcao
    }
    return render(request, 'atividades/painel_correcao.html', contexto)