from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Curso, Topico, Resposta
from atividades.models import Presenca, Atividade, Submissao, Quiz, Questao, Alternativa, ResultadoQuiz
from datetime import date
from .forms import TopicoForm, RespostaForm
import google.generativeai as genai
from django.conf import settings
from django.http import JsonResponse

# --- VIEWS DO CURSO ---

@login_required
def lista_cursos(request):
    usuario_logado = request.user
    cursos = None
    cursos_pendentes = None 
    data_hoje = date.today()

    if usuario_logado.perfil == 'PR': 
        cursos = Curso.objects.filter(professor=usuario_logado)
    
    elif usuario_logado.perfil == 'AL': 
        cursos = usuario_logado.cursos_matriculados.all()
        
        presencas_hoje_ids = Presenca.objects.filter(
            aluno=usuario_logado, 
            data=data_hoje, 
            presente=True
        ).values_list('curso_id', flat=True)
        
        cursos_pendentes = cursos.exclude(id__in=presencas_hoje_ids)
        
    else: 
        cursos = Curso.objects.all()

    contexto = {
        'cursos': cursos,
        'cursos_pendentes': cursos_pendentes 
    }
    return render(request, 'cursos/lista_cursos.html', contexto)


@login_required
def detalhe_curso(request, curso_id):
    curso = get_object_or_404(Curso, pk=curso_id)
    materiais = curso.materiais.all()
    usuario_logado = request.user
    
    atividades = curso.atividades.order_by('data_entrega')
    quizzes = curso.quizzes.all() 
    
    if usuario_logado.perfil == 'AL':
        submissoes = Submissao.objects.filter(
            aluno=usuario_logado, 
            atividade__in=atividades
        ).select_related('atividade')
        
        submissoes_map = {sub.atividade.id: sub for sub in submissoes}
        
        for tarefa in atividades:
            submissao_aluno = submissoes_map.get(tarefa.id)
            if submissao_aluno:
                tarefa.status_envio = "Enviado"
                if submissao_aluno.nota is not None:
                    tarefa.status_envio = "Corrigido"
                    tarefa.nota_aluno = submissao_aluno.nota
            else:
                tarefa.status_envio = "Pendente"

    presenca_hoje = None
    if usuario_logado.perfil == 'AL' and usuario_logado in curso.alunos.all():
        try:
            presenca_registrada = Presenca.objects.get(aluno=usuario_logado, curso=curso, data=date.today())
            presenca_hoje = presenca_registrada.presente
        except Presenca.DoesNotExist:
            presenca_hoje = False

    contexto = {
        'curso': curso,
        'materiais': materiais,
        'presenca_hoje': presenca_hoje,
        'atividades': atividades,
        'quizzes': quizzes, 
    }
    return render(request, 'cursos/detalhe_curso.html', contexto)


# --- VIEWS DO FÓRUM ---

@login_required
def criar_topico(request, curso_id):
    curso = get_object_or_404(Curso, pk=curso_id)
    
    if request.method == 'POST':
        form = TopicoForm(request.POST)
        if form.is_valid():
            topico = form.save(commit=False)
            topico.curso = curso
            topico.autor = request.user
            topico.save()
            return redirect('detalhe_topico', curso_id=curso.id, topico_id=topico.id)
    else:
        form = TopicoForm()
        
    contexto = {'form': form, 'curso': curso}
    return render(request, 'cursos/criar_topico.html', contexto)

@login_required
def detalhe_topico(request, curso_id, topico_id):
    curso = get_object_or_404(Curso, pk=curso_id)
    topico = get_object_or_404(Topico, pk=topico_id)
    
    if request.method == 'POST':
        form = RespostaForm(request.POST)
        if form.is_valid():
            resposta = form.save(commit=False)
            resposta.topico = topico
            resposta.autor = request.user
            resposta.save()
            return redirect('detalhe_topico', curso_id=curso.id, topico_id=topico.id)
    else:
        form = RespostaForm()
    
    contexto = {
        'curso': curso,
        'topico': topico,
        'respostas': topico.respostas.all(),
        'form': form
    }
    return render(request, 'cursos/detalhe_topico.html', contexto)

# --- FUNCIONALIDADE PDF ---

from django.http import FileResponse
import io
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4

@login_required
def gerar_declaracao(request, curso_id):
    curso = get_object_or_404(Curso, pk=curso_id)
    aluno = request.user
    
    if aluno.perfil != 'AL' or aluno not in curso.alunos.all():
        return redirect('detalhe_curso', curso_id=curso.id)

    buffer = io.BytesIO()
    p = canvas.Canvas(buffer, pagesize=A4)
    
    p.setFont("Helvetica-Bold", 24)
    p.drawString(100, 750, "CLASSE DIGITAL")
    p.setLineWidth(1)
    p.line(100, 730, 500, 730)
    
    p.setFont("Helvetica-Bold", 18)
    p.drawString(100, 680, "DECLARAÇÃO DE MATRÍCULA")
    
    p.setFont("Helvetica", 12)
    texto = f"Declaramos para os devidos fins que o(a) aluno(a):"
    p.drawString(100, 630, texto)
    
    p.setFont("Helvetica-Bold", 14)
    nome_completo = f"{aluno.first_name} {aluno.last_name} ({aluno.username})"
    p.drawString(100, 610, nome_completo)
    
    p.setFont("Helvetica", 12)
    p.drawString(100, 580, f"Está regularmente matriculado(a) no curso:")
    
    p.setFont("Helvetica-Bold", 14)
    p.drawString(100, 560, f"{curso.titulo}")
    
    p.setFont("Helvetica", 10)
    from datetime import datetime
    data_hoje = datetime.now().strftime("%d/%m/%Y")
    
    p.drawString(100, 450, f"Data de emissão: {data_hoje}")
    p.drawString(100, 430, "Autenticação Digital: Válido em todo o território nacional.")
    
    p.line(100, 400, 300, 400)
    p.drawString(100, 385, "Coordenação Classe Digital")

    p.showPage()
    p.save()

    buffer.seek(0)
    return FileResponse(buffer, as_attachment=True, filename=f'declaracao_{curso.id}.pdf')


# --- FUNCIONALIDADE IA (TUTOR VIRTUAL) ---

@login_required
def tutor_ia(request, curso_id):
    curso = get_object_or_404(Curso, pk=curso_id)
    
    if request.method == 'POST':
        pergunta = request.POST.get('pergunta')
        
        if not pergunta:
            return JsonResponse({'erro': 'Por favor, digite uma pergunta.'}, status=400)

        try:
            # Configura a API (remove espaços por segurança)
            api_key = settings.GEMINI_API_KEY.strip()
            genai.configure(api_key=api_key)
            
            # MUDANÇA CRUCIAL: Usando 'gemini-2.0-flash' que está na sua lista!
            model = genai.GenerativeModel('gemini-2.0-flash')
            
            contexto = f"""
            Você é um tutor virtual especializado no curso de '{curso.titulo}'.
            O aluno fez a seguinte pergunta: '{pergunta}'.
            Responda de forma didática e resumida (máximo 3 parágrafos).
            """
            
            response = model.generate_content(contexto)
            return JsonResponse({'resposta': response.text})
            
        except Exception as e:
            return JsonResponse({'erro': f'Erro IA: {str(e)}'}, status=500)

    return render(request, 'cursos/tutor_ia.html', {'curso': curso})