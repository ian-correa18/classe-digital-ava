# atividades/admin.py
from django.contrib import admin
from .models import Atividade, Submissao, Presenca, Quiz, Questao, Alternativa, ResultadoQuiz

# Configuração para criar Alternativas DENTRO da tela de Questão
class AlternativaInline(admin.TabularInline):
    model = Alternativa
    extra = 4 # Mostra 4 espaços para alternativas por padrão

class QuestaoAdmin(admin.ModelAdmin):
    inlines = [AlternativaInline]

# Configuração para criar Questões DENTRO da tela de Quiz
class QuestaoInline(admin.StackedInline):
    model = Questao
    extra = 1

class QuizAdmin(admin.ModelAdmin):
    inlines = [QuestaoInline]

# Registra tudo
admin.site.register(Atividade)
admin.site.register(Submissao)
admin.site.register(Presenca)
admin.site.register(ResultadoQuiz)

# Registra os Quizzes com a configuração especial
admin.site.register(Quiz, QuizAdmin)
admin.site.register(Questao, QuestaoAdmin) # Opcional, se quiser editar questões isoladas