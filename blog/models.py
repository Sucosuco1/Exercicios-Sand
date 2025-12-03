# models.py
from django.db import models

class Pessoa(models.Model):
    nome = models.CharField(max_length=100)
    cpf = models.CharField(max_length=14) # Ex: 000.000.000-00
    email = models.EmailField()
    telefone = models.CharField(max_length=20)
    data_nascimento = models.DateField()
    rg = models.CharField(max_length=20)
    endereco = models.CharField(max_length=200, verbose_name="Endereço")
    bairro = models.CharField(max_length=100)

    def __str__(self):
        return self.nome
    

class Post(models.Model):
    titulo = models.CharField(max_length=200)
    conteudo = models.TextField()
    data_criacao = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titulo