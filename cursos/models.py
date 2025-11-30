from django.db import models
from usuarios.models import Usuario

class Curso(models.Model):
    titulo = models.CharField(max_length=200)
    descricao = models.TextField()
    professor = models.ForeignKey(Usuario, on_delete=models.SET_NULL, null=True, limit_choices_to={'perfil': 'PR'})
    alunos = models.ManyToManyField(Usuario, related_name='cursos_matriculados', limit_choices_to={'perfil': 'AL'})

    def __str__(self):
        return self.titulo

class Material(models.Model):
    curso = models.ForeignKey(Curso, on_delete=models.CASCADE, related_name='materiais')
    titulo = models.CharField(max_length=150)
    arquivo = models.FileField(upload_to='materiais_curso/')
    data_publicacao = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.titulo} ({self.curso.titulo})"
    
    # cursos/models.py

# ... (modelos Curso e Material estão acima) ...

class Topico(models.Model):
    curso = models.ForeignKey(Curso, on_delete=models.CASCADE, related_name='topicos')
    autor = models.ForeignKey(Usuario, on_delete=models.CASCADE)
    titulo = models.CharField(max_length=200)
    texto = models.TextField()
    data_criacao = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titulo

class Resposta(models.Model):
    topico = models.ForeignKey(Topico, on_delete=models.CASCADE, related_name='respostas')
    autor = models.ForeignKey(Usuario, on_delete=models.CASCADE)
    texto = models.TextField()
    data_criacao = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Resposta de {self.autor} em {self.topico}"