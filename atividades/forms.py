from .models import Submissao
from django import forms
from .models import Atividade

# Criamos um widget para o campo de data, para que apareça um calendário
class DateInput(forms.DateInput):
    input_type = 'date'

class AtividadeForm(forms.ModelForm):
    class Meta:
        model = Atividade
        # Campos que o professor vai preencher:
        fields = ['titulo', 'descricao', 'data_entrega']

        # Widgets para estilizar o formulário
        widgets = {
            'data_entrega': DateInput(),
        }

        # ... (o AtividadeForm continua aqui em cima) ...

# ADICIONE ESTE NOVO FORMULÁRIO
class SubmissaoForm(forms.ModelForm):
    class Meta:
        model = Submissao
        # O aluno só precisa de preencher este campo:
        fields = ['arquivo_enviado']

        widgets = {
            'arquivo_enviado': forms.FileInput(attrs={'class': 'form-control'}),
        }
        labels = {
            'arquivo_enviado': 'Selecione o seu ficheiro para enviar'
        }