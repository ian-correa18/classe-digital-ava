from django.contrib.auth.models import AbstractUser
from django.db import models

class Usuario(AbstractUser):
    class Perfil(models.TextChoices):
        ALUNO = 'AL', 'Aluno'
        PROFESSOR = 'PR', 'Professor'
        ADMIN = 'AD', 'Admin'

    perfil = models.CharField(max_length=2, choices=Perfil.choices, default=Perfil.ALUNO)