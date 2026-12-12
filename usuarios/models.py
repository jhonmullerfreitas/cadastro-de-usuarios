from django.db import models

class Usuario(models.Model):
    nome = models.CharField(max_length=255)
    cpf = models.CharField(unique=True, max_length=11)
    email = models.EmailField(unique=True)
    nascimento = models.DateField()
    criado_em = models.DateTimeField()
    atualizado_em = models.DateTimeField()