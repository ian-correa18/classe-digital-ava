# usuarios/forms.py
from django.contrib.auth.forms import UserCreationForm
from .models import Usuario

class CustomUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = Usuario
        # Campos que aparecerão no formulário de cadastro.
        # Adicionamos 'email' ao formulário padrão.
        fields = UserCreationForm.Meta.fields + ('email',)