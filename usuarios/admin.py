# usuarios/admin.py

from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Usuario

# Crie uma classe de Admin customizada que herda da padrão (UserAdmin)
class CustomUsuarioAdmin(UserAdmin):
    # Pega todas as seções de campos da página de admin padrão...
    # e adiciona uma nova seção no final.
    fieldsets = UserAdmin.fieldsets + (
        # ('Título da Seção', {'fields': ('campo1', 'campo2')})
        ('Informações Adicionais', {'fields': ('perfil',)}),
    )
    # Faz o mesmo para a página de ADICIONAR um novo usuário
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Informações Adicionais', {'fields': ('perfil',)}),
    )

# Agora, registre o seu modelo Usuario usando a classe customizada em vez da padrão
admin.site.register(Usuario, CustomUsuarioAdmin)