from django.db import models
from cursos.models import Curso
from usuarios.models import Usuario

class Atividade(models.Model):
    curso = models.ForeignKey(Curso, on_delete=models.CASCADE, related_name='atividades')
    titulo = models.CharField(max_length=200)
    descricao = models.TextField()
    data_entrega = models.DateTimeField()

    def __str__(self):
        return self.titulo

class Submissao(models.Model):
    atividade = models.ForeignKey(Atividade, on_delete=models.CASCADE, related_name='submissoes')
    aluno = models.ForeignKey(Usuario, on_delete=models.CASCADE)
    arquivo_enviado = models.FileField(upload_to='submissoes/')
    data_envio = models.DateTimeField(auto_now_add=True)
    nota = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    feedback = models.TextField(blank=True)

    def __str__(self):
        return f"Submissão de {self.aluno.username} para {self.atividade.titulo}"

    # atividades/models.py

# ... (classes Atividade e Submissao continuam aqui) ...

# ADICIONE A NOVA CLASSE ABAIXO
class Presenca(models.Model):
    aluno = models.ForeignKey(Usuario, on_delete=models.CASCADE, limit_choices_to={'perfil': 'AL'})
    curso = models.ForeignKey(Curso, on_delete=models.CASCADE)
    data = models.DateField()
    presente = models.BooleanField(default=False)

    # Esta classe Meta garante que um aluno não pode ter mais de um registro
    # de presença para o mesmo curso no mesmo dia.
    class Meta:
        unique_together = ('aluno', 'curso', 'data')

    def __str__(self):
        status = "Presente" if self.presente else "Ausente"
        return f"{self.aluno.username} - {self.curso.titulo} em {self.data}: {status}"
    
    # atividades/models.py

# ... (Mantenha os modelos Atividade, Submissao e Presenca que já existem) ...

# ==================================================
# NOVOS MODELOS PARA O SISTEMA DE QUIZ
# ==================================================

class Quiz(models.Model):
    curso = models.ForeignKey(Curso, on_delete=models.CASCADE, related_name='quizzes')
    titulo = models.CharField(max_length=200)
    descricao = models.TextField(blank=True)
    
    def __str__(self):
        return self.titulo

class Questao(models.Model):
    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE, related_name='questoes')
    enunciado = models.TextField()
    
    def __str__(self):
        return f"{self.enunciado[:50]}..."

class Alternativa(models.Model):
    questao = models.ForeignKey(Questao, on_delete=models.CASCADE, related_name='alternativas')
    texto = models.CharField(max_length=300)
    is_correta = models.BooleanField(default=False)
    
    def __str__(self):
        return self.texto

class ResultadoQuiz(models.Model):
    aluno = models.ForeignKey(Usuario, on_delete=models.CASCADE)
    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE)
    nota = models.DecimalField(max_digits=5, decimal_places=2)
    data_realizacao = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.aluno.username} - {self.quiz.titulo}: {self.nota}"